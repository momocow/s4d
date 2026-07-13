## Context

The `s4d` plugin forks an adopter's OpenSpec base schema and bakes in a DDD layer:
DDD template sections, copied rule packs (`core` + selected frameworks), and
rule-injection snippets in the fork's `design`/`specs`/`apply`/`verify`
instructions. DDD reaches an adopter through those four **injection sites**, each
optional.

Two structural problems motivate this change:

1. **The design phase never consults the rule packs.** Only the `apply` snippet
   points at `rules/`. But the `core` pack is dominated by *design-time modeling*
   rules — `AGG` boundaries/transactions, `ENT`/`VO` classification, `EVT`
   modeling, `ACL` context map, `LANG` ubiquitous language, `REPO-1`, `SVC-1`,
   `DEP-2`. Each rule is a modeling statement with a code-level `Check:` attached.
   The design template restates a subset as prose — a hand-maintained shadow that
   drifts (the phantom `CORE-*` ids proved it).
2. **Injection-site combinations are handled silently.** The skill "skips +
   reports" absent sites but never says whether the resulting combination yields
   coherent or degenerate DDD, and offers no way to remedy a missing site.
3. **Verify cannot enforce anything.** The conformance layer is advisory-only, so
   even a hard invariant (a value object with a setter, a domain file importing a
   framework) cannot block verify. The adopter wants real enforcement for the
   rules that warrant it.

Load-bearing fact: rule-pack **copying is unconditional** — packs always land in
`rules/` regardless of which sites exist. The sites decide *which phase DDD is
activated in*, not whether rules exist. Historically nothing was a hard gate; this
change makes verify **severity-gated** so `error`-severity rules block while
`warn`/`info` stay advisory (D8).

Constraint: the skill must remain deterministic (the CLI goal). This change
reorganizes static assets, tightens the validator, and adds a severity dimension —
it adds no model judgment; the one interactive branch (opt-in remediation, D7) is
an explicit user choice, not inference.

## Goals / Non-Goals

**Goals:**
- Make the design phase consult the framework-agnostic modeling rules.
- Reduce the rule context each phase loads (design ≠ everything).
- Kill the template-shadow drift class by organizing rules so phases reference
  them directly.
- Give the four injection sites an explicit two-tier contract (forbid vs warn),
  with an opt-in path to remedy a missing site.
- Let verify **enforce** hard invariants via a per-rule severity, while heuristic
  checks stay advisory.
- Correct the verify conformance layer's rule-id references.

**Non-Goals:**
- Per-rule *phase* metadata / tagging (rejected in favor of file-split). Note:
  per-rule *severity* IS added (D8) — it governs enforcement, not phase routing.
- Phase-splitting the framework packs (they stay flat; they are
  implementation-oriented).
- Changing any rule's normative *content* — the MUST/SHALL clauses are untouched.
  (Per-rule changes are limited to relocation, a `Severity` annotation, and one
  added `Check:` on `VO-3` to match its `ENT-2`/`AGG-3` siblings — a non-normative
  detection signal.)
- Building the preflight validator / CLI (future direction; this change only
  surfaces classification in the skill's Step 6 report and defines the `--fix` flag
  semantics without building the CLI).
- Removing rules an adopter deselects (pruning remains out of scope, as today).
- A standalone static-analysis engine — enforcement rides the existing verify-phase
  checks + reviewer/subagent judgment.

## Decisions

### D1: Two-tier injection-site combination contract
- **Choice:** classify combinations into (a) **hard error** — injection is
  structurally impossible: no artifact-by-id model, an instruction field that is
  not a block scalar, or none of the four sites present; and (b) **warn + explain
  consequence** — injectable but degenerate: e.g. `design` without `specs`
  (glossary orphaned, `LANG-1` inert), or any authoring site without `apply`
  (rules copied but never activated in code).
- **Rationale:** forbid only what we cannot correctly execute; the adopter owns
  their base schema, so we don't refuse to run because their base lacks (say) a
  `verify` artifact — we report the reduced reach and let them decide.
- **Alternatives considered:** *forbid degenerate combos* (rejected — overrides
  the adopter's schema choice); *warn on everything including the impossible*
  (rejected — a structurally impossible injection should fail loudly, not warn).

### D2: Wire the design phase to rules via file-split, not per-rule tagging
- **Choice:** organize rule files so each phase's instruction points at just the
  files it needs — "files are the tag."
- **Rationale:** avoids adding metadata to ~30 rules and a validator dimension to
  enforce it; reduces the context each phase loads.
- **Alternatives considered:** *minimal — point `design` at all packs like `apply`*
  (rejected — design would load implementation-mechanics noise); *per-rule phase
  tags rendered into subsets* (rejected — heavier, touches every rule, needs new
  validation).

### D3: Phase-first folder layout
- **Choice:**
  - `rules/core/modeling/` (design + apply + verify): `language.md` (LANG-1..3,
    ACL-1), `tactical.md` (ENT-1,2, VO-1..4, SVC-1), `aggregates.md`
    (AGG-1,2,3,5,6,7), `events.md` (EVT-1,2,4,5), `repositories.md` (REPO-1),
    `coupling.md` (DEP-2).
  - `rules/core/implementation/` (apply + verify only): `layering.md` (DEP-1,
    REPO-2), `behavior.md` (CQS-1,2,3, EVT-3, AGG-4).
- **Rationale:** delivers real design-context reduction; draws the DDD line —
  framework-agnostic modeling at design, vendor/impl specifics at implementation.
- **Alternatives considered:** *concept-cohesive files mapped to a phase* (rejected
  — keeps concepts whole but barely shrinks design context, since almost every
  concept is design-relevant; only `CQS`-type mechanics would be excluded).

### D4: Recursive rule discovery in the validator
- **Choice:** change `assets/validate_rules.py` to discover core rule files
  recursively (its current `glob("*.md")` is non-recursive and would find nothing
  once rules are nested).
- **Rationale:** required by D3; framework packs stay flat and keep validating.
- **Alternatives considered:** *enumerate the two subfolders explicitly* (rejected
  — brittle; recursion generalizes to any future grouping).

### D5: Design reads core modeling only; framework packs stay flat
- **Choice:** the `design` instruction references `rules/core/modeling/` only;
  `apply`/`verify` reference modeling + implementation + each framework pack.
- **Rationale:** design is framework-agnostic; framework packs are
  implementation-oriented, so they belong at apply/verify, keeping design context
  minimal and vendor-neutral.

### D6: Correct the verify conformance rule ids in-spec
- **Choice:** replace `CORE-7`→`DEP-1`, `CORE-2`→`VO-2`, and the `CORE-*`/`NEST-*`
  scheme with bare core ids + `NEST:*` in `ddd-conformance-verify`.
- **Rationale:** the spec is the SSoT and still carries the same phantom ids the
  snippet bug-fix corrected; leaving it stale re-introduces drift.

### D7: Opt-in remediation for a missing injection site
- **Choice:** when a warn-tier consequence is caused by a *missing artifact*, the
  skill offers to scaffold it — but only on explicit request (interactive confirm
  or a `--fix` flag). Scaffolding a `design`/`specs` artifact creates the template
  file with the s4d DDD marker section and registers the artifact in `schema.yaml`
  with an instruction carrying the s4d snippet; `apply`/`verify` get the
  instruction. Never automatic.
- **Rationale:** a warning the adopter can't act on is a dead end; giving them a
  one-command fix closes the loop. Gating on explicit request preserves the
  principle that the adopter owns their schema — s4d does not silently add a
  workflow phase they didn't choose.
- **Consequence (recorded):** this shifts s4d from *"inject into existing sites"*
  to *"optionally complete missing sites."* Determinism is preserved — remediation
  is an explicit user-selected branch, not inference.
- **Alternatives considered:** *auto-scaffold whenever a site is missing* (rejected
  — imposes structure the adopter may not want); *warn only, no fix* (rejected — the
  feedback that motivated D7).

### D8: Per-rule severity + severity-gated verify enforcement
- **Choice:** every rule (core and framework) declares a required
  `Severity: error | warn | info`. Verify becomes severity-gated: a detected
  `error`-severity violation **blocks** verify; `warn`/`info` are advisory.
  `validate_rules.py` validates that every rule declares a value from the allowed
  set. Detection = the existing cheap checks + verify-phase reviewer/subagent
  judgment.
- **Rationale:** the adopter wants verify to actually enforce hard invariants;
  severity lets each rule declare its own enforceability so heuristic checks don't
  block legitimate work.
- **Severity ≠ importance.** Severity encodes *enforceability / detection tier*,
  not how important a rule is (importance lives in the rule's MUST/SHALL wording).
  The `warn`/`info` line follows the rule's `Check:` — a rule with an automated
  check is `warn`, one without is `info`; both are advisory (non-blocking). Only
  `error` blocks.
- **Assignment (reviewed — covers all 30 core rules):**
  - `error` (blocks verify) — hard-MUST invariants with a reliable check: `VO-2`
    (VO setter), `EVT-2` (event setter), `DEP-1` (framework import in domain),
    `REPO-2` (concrete repo in domain), `AGG-6` (aggregate held by object reference
    rather than id). Caveat: `AGG-6` fires reliably only when the verify
    reviewer/subagent knows which types are aggregate roots — acceptable here
    because detection includes reviewer judgment, not pure static analysis.
  - `warn` (advisory, has a check): `AGG-5`, `ENT-2`, `AGG-3`, `AGG-4`, `SVC-1`,
    `EVT-5`, `LANG-1`, `LANG-2`, `DEP-2`, `ACL-1`, `CQS-1`, `CQS-3`, `VO-3`.
  - `info` (advisory, no check — checklist-only): `ENT-1`, `VO-1`, `VO-4`,
    `AGG-1`, `AGG-2`, `AGG-7`, `REPO-1`, `EVT-1`, `EVT-3`, `EVT-4`, `LANG-3`,
    `CQS-2`.
- **Framework packs get severities by the same principle** (the validator
  enforces severity on every rule, core and pack). For `nestjs` (19 rules):
  `error` only for the domain-purity import violations with reliable checks —
  `NEST:AGG-1` (runtime framework dep in domain) and `NEST:REPO-2` (infra/ORM
  import in use-case/domain); `warn` for the heuristic-check rules; `info` for the
  no-check rules (`NEST:ENT-1`, `NEST:PERS-2`, `NEST:REPO-1`, `NEST:VO-1`,
  `NEST:DI-1`).
- **Rule-pack gap fixed in passing:** `VO-3` (value objects validate on
  construction) shipped with no `Check:`, unlike its siblings `ENT-2`/`AGG-3`
  (same always-valid invariant for entities/aggregates). This change adds the
  parallel check — *a value-object constructor/factory that assigns fields with no
  validation guard → warn* — which is a non-normative detection signal (the MUST
  clause is unchanged) and moves `VO-3` from `info` to `warn`.
- **Alternatives considered:** *keep verify advisory* (rejected — the feedback);
  *block on every check* (rejected — heuristics would false-positive and block real
  work).

## Risks / Trade-offs

- [Trade-off] Phase-first split **fragments a few concepts** across folders
  (`AGG-4` → `behavior.md`, `EVT-3` → `behavior.md`, `DEP-1`/`REPO-2` →
  `layering.md`), so a concept is no longer in one file. → Accepted: ids stay
  stable and unique; `Refines:` targets resolve against the *combined* id set
  regardless of file, so cross-file refinement still validates.
- [Risk] **Enforcement false positives.** A `warn`-worthy heuristic promoted to
  `error` would block legitimate work at verify. → Mitigation: reserve `error` for
  hard-MUST invariants with low-false-positive checks (D8 policy); everything
  uncertain stays `warn`/`info`. `error` is conservative by default.
- [Risk] **Snippet coupling** with the item-1 bug-fix commit — this change rewrites
  the same `apply`/`verify` snippets. → Mitigation: this change owns the final
  snippet text; the bug-fix stands alone if this change stalls.
- [Trade-off] Opt-in remediation (D7) lets s4d add a workflow phase to the
  adopter's schema. → Accepted: gated on explicit request; default is warn-only, so
  s4d never imposes structure silently.
- [Trade-off] Validator recursion also makes framework-pack discovery recursive.
  → Accepted: packs are flat today; recursion is a strict superset.

## Migration Plan

No deployment / API / DB impact — this is a plugin asset reorganization.

1. Relocate core rule content into `modeling/` + `implementation/` (content
   unchanged) and add a `Severity` to each rule; delete the old flat files.
2. Make the validator recursive and add severity validation; confirm it prints `ok`.
3. Update the three instruction snippets for per-phase referencing (verify snippet
   becomes severity-gated).
4. Update `SKILL.md` (asset list; Step 6 combination report + opt-in remediation)
   and `CLAUDE.md` (layout + rule format with `Severity`).
5. Update the affected capability specs.

Since the plugin is unpublished with no existing adopter forks, there is **no
flat→nested migration** — a plain overwrite copy of the stable layout suffices.

**Rollback:** revert the change; the flat layout, prior snippets, and advisory-only
verify return. Rule ids/content are unchanged, so no adopter data migration.

## Open Questions

- The D8 severity assignment is a starting policy — which rules are `error` vs
  `warn` warrants a review pass during implementation (esp. whether any modeling
  rule without an automated check should ever be `error`).
- Do we ever phase-split framework packs, or keep them flat indefinitely?
  (Deferred — flat for now.)
