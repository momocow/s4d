<!--
Raw capture of the design exploration that led to this change. This brainstorm
happened verbally across a working session (not via a fresh superpowers:brainstorming
run) — all major forks were resolved live with the user via AskUserQuestion, so this
is a faithful decision-log capture of that conversation rather than a from-scratch
exploration. Decision-log format: background → decision chain → trade-offs.
-->

# Brainstorm — phase-first rule packs + injection-site combination contract

## Background

The session started as a determinism assessment: *is the `adopt-openspec` skill
deterministic enough to become a CLI command?* Reading the skill + assets showed
it is essentially deterministic given fixed inputs (base schema, packs, name) —
every step is a pure file transformation copying verbatim from static assets. The
only model-dependent step (YAML block-scalar editing in `schema.yaml`) is actually
the *weakest* link, i.e. an argument **for** a CLI, not against.

Reframing "how many schema shapes exist in the wild?" → "how many can we *support*?"
turned the question into a design decision: support = conformance to a structural
contract, not a census. That surfaced the injection-site model: DDD reaches an
adopter through four sites — `design`, `specs`, `apply`, `verify` — each optional.

Investigating "what does each combination actually do?" produced three findings:

1. **Snippet drift (bug):** `apply`/`verify` instruction snippets referenced a
   phantom scheme (`core.md`, `frameworks/*.md`, `CORE-*` ids) that no longer
   resolves. → Fixed directly (out of scope here; committed as `🐛 Fix phantom
   rule ids/paths…`).
2. **The design phase never consulted the rule packs.** Only `apply` points at
   `rules/`. Yet the core pack is *dominated by design-time modeling rules*
   (AGG boundaries/transactions, ENT/VO classification, EVT modeling, ACL context
   map, LANG ubiquitous language, REPO-1, SVC-1). The design template restates a
   subset as prose — a hand-maintained shadow that drifts (finding 1 proved it).
3. **No combination-classification contract.** The skill only "skips + reports"
   absent sites; it never classifies whether the resulting combination yields
   coherent vs degenerate DDD.

## Key insight (load-bearing)

Rule-pack **copying is unconditional** — the packs always land in `rules/`
regardless of which of the four sites exist. So the sites don't decide *whether
rules exist*, they decide *which workflow phase DDD is activated in*. And nothing
is ever a hard gate — even `verify` is explicitly advisory. "Enforcement" is really
**per-phase activation**.

Corollary: most DDD rules are modeling rules *with a code-level `Check:` attached*.
The rule statement is design-time; the `Check:` is its code-time projection.

## Decision chain

**Q1 — For weak/degenerate site combinations, forbid or warn?**
→ **Two tiers.** Forbid (hard error) only what we *cannot correctly execute*:
no artifact-by-id model; an instruction field that isn't a block scalar; none of
the four sites present. Warn + explain consequence for what *runs but is degenerate*:
e.g. `design` without `specs` (glossary orphaned, LANG-1 inert); any authoring site
without `apply` (rules copied but never activated in code).
Principle: **the adopter owns their base schema** — we don't refuse to run because
their base lacks, say, a `verify` artifact; we report the reduced reach and let
them decide.

**Q2 — Should the design phase consult the rule packs? By what mechanism?**
→ Yes (fixes finding 2). Mechanism options weighed:
  - (a) minimal: point `design.snippet.md` at the packs like `apply` does;
  - (b) per-rule phase tags rendered into subsets;
  - **chosen: split rules into files by phase-relevance** ("files are the tag").
    Rejected per-rule tagging to avoid touching 30 rules with metadata and to
    reduce the context each phase loads.

**Q3 — What split axis / granularity?**
→ **Phase-first folders.** `rules/core/modeling/` (read at design + apply + verify)
vs `rules/core/implementation/` (apply + verify only).
Trade-off acknowledged: DDD rules are *overwhelmingly* design-relevant, so a split
that meaningfully shrinks design context **must** fragment a few concepts
(AGG-4 leaves aggregates → behavior; EVT-3 leaves events → behavior; DEP-1/REPO-2
→ layering). The concept-cohesive alternative keeps concepts whole but barely
reduces design context (only CQS-type mechanics excluded), defeating the goal.
Chose phase-first for real context reduction; accept the concept fragmentation.

**Q4 — Route these changes through opsx?**
→ Yes for findings 2 + 3 (this change): architectural layout + validation-contract
change, and a new capability. Finding 1 stayed a direct bug-fix commit.

## Chosen rule → file assignment

`rules/core/modeling/` (design + apply + verify):
- `language.md` — LANG-1, LANG-2, LANG-3, ACL-1
- `tactical.md` — ENT-1, ENT-2, VO-1, VO-2, VO-3, VO-4, SVC-1
- `aggregates.md` — AGG-1, AGG-2, AGG-3, AGG-5, AGG-6, AGG-7
- `events.md` — EVT-1, EVT-2, EVT-4, EVT-5
- `repositories.md` — REPO-1
- `coupling.md` — DEP-2

`rules/core/implementation/` (apply + verify only):
- `layering.md` — DEP-1, REPO-2
- `behavior.md` — CQS-1, CQS-2, CQS-3, EVT-3, AGG-4

Rule **content is unchanged** — relocation only. The rule-entry-format doc comment
(currently atop `aggregates.md`) is preserved.

## Design trade-offs & consequences

- **Framework packs stay flat** (not phase-split). Rationale: framework packs are
  implementation-oriented; design is framework-agnostic. So **design reads core
  modeling only**; framework packs + implementation-mechanics rules enter at apply.
  This draws a clean DDD line: framework-agnostic modeling at design, vendor
  specifics at implementation.
- **Discovery must go recursive.** `validate_rules.py` uses `glob("*.md")`
  (non-recursive); nesting core rules under subfolders would find nothing. Change
  to recursive discovery — framework packs (flat) keep working.
- **Snippet coupling.** This change rewrites the same `apply`/`verify` snippets the
  finding-1 bug-fix touched, plus `design.snippet.md`.
- **Combination contract scope:** near-term surface classification in the skill's
  Step 6 report; a preflight validator (mirror of `validate_rules.py`) feeding the
  eventual CLI is noted as future direction, not built here.
- **Determinism preserved:** none of this adds model judgment to the skill; it
  reorganizes static assets and tightens the validator — keeping the CLI goal on
  track.
