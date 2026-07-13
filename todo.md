# s4d adopt-openspec — findings to resolve

Three findings surfaced while assessing whether `adopt-openspec` is deterministic
(toward making it a CLI). Resolve one by one.

---

## 1. `apply` / `verify` instruction snippets reference a phantom id/layout scheme  ⟵ start here

**Type:** bug fix (no contract change) → direct.

**Problem:** the snippets point at ids and files that no longer exist.

- `assets/instructions/apply.snippet.md`
  - says *"always apply `core.md` (CORE-*)"* — but core lives in `rules/core/*.md`
    (a folder of files), and there is **no `CORE-*` id namespace**.
  - says *"each copied `frameworks/*.md` pack"* — packs are copied to
    `rules/<pack>/` (e.g. `rules/nestjs/`), not `frameworks/*.md`.
- `assets/instructions/verify.snippet.md`
  - *"domain-layer file importing a framework/infra package → CORE-7"* — real id is **DEP-1**.
  - *"value-object class exposing a setter → CORE-2"* — real id is **VO-2**.

**Real id scheme (confirmed):** bare concept prefixes for core
(`ENT-*, VO-*, AGG-*, EVT-*, LANG-*, DEP-*, ACL-*, CQS-*, SVC-*, REPO-*`) and
namespaced `NEST:*` for framework packs.

**Resolution:** rewrite both snippets to reference the real folder layout
(`rules/core/`, `rules/<pack>/`) and real ids. Re-run `validate_rules.py` (should
still print `ok` — snippets aren't validated, but confirm nothing else broke) and,
if practical, `openspec schema validate` on a fork.

**Status:** [x] DONE + COMMITTED — snippets now reference `rules/core/`,
`rules/<pack>/` and real ids (DEP-1, VO-2). `validate_rules.py` prints `ok`; no
phantom refs remain. Committed as `🐛 Fix phantom rule ids/paths…` on branch
`fix-ddd-snippet-id-drift` (e2fe9cd). NOTE: item 2 will rewrite these same
snippets for the modeling/implementation split.

> Routing decision: items 2 + 3 go through **/opsx:propose** (architectural
> layout + validation-contract change, and a new capability). Item 1 stayed a
> direct bug-fix commit.

---

## 2. The design phase never consults the rule packs

**Type:** behavior change → needs a design decision before editing.

**Problem:** only `apply.snippet.md` points at `rules/`. But the core pack is
*dominated by design-time modeling rules* (AGG-1/5/6/7 boundaries &
transactions, ENT/VO classification, EVT-1/4/5 event modeling, ACL-1 context map,
LANG-1..3 ubiquitous language, REPO-1, SVC-1, DEP-1/2 layering). The design
template restates a subset of these as prose prompts — a hand-maintained
*shadow* of the rules that can (and item 1 shows, does) drift.

Also: rules carry no phase metadata, so the system can't route
"modeling → design, code → apply" automatically.

**Decision (user):** split rules into files by phase-relevance instead of
per-rule tagging — "files are the tag," reduces context each phase loads. Each
instruction snippet points at the files/folder for its phase:
- **design** reads the *modeling* files only (what to model + how to structure it).
- **apply / verify** read *everything* (modeling files are a subset of what they need).

Open sub-decision: split axis / granularity (see question to user) — concept-cohesive
vs phase-cohesive folders.

**Status:** [x] IMPLEMENTED in change `phase-first-rule-packs` — phase-first
folders (`modeling/`+`implementation/`), recursive validator, per-phase snippet
referencing, and a per-rule `Severity` gating verify enforcement. See
`openspec/changes/phase-first-rule-packs/`.

---

## 3. No combination-classification contract for {design, specs, apply, verify}

**Type:** capability (skill report today; future CLI) → design decision.

**Problem:** the skill does "skip + report" per absent site (Step 3/4/6) but does
not classify the *resulting combination* or warn about degenerate ones. Two tiers
were identified:
- **Hard error (forbid):** injection structurally impossible — no artifact-by-id
  model; instruction not a block scalar; none of the four sites present.
- **Warn + explain (allow):** injectable but weak — e.g. `design` without `specs`
  (glossary orphaned, LANG-1 inert); authoring sites without `apply` (rules copied
  but never activated in code).

Principle: **forbid only what we cannot correctly execute; warn about what runs
but yields degenerate DDD** (the adopter owns their base schema).

**Resolution:** encode the two-tier classification. Near-term in the skill's
Step 6 report; longer-term as a preflight validator (mirror of `validate_rules.py`)
for the CLI.

**Status:** [x] IMPLEMENTED in change `phase-first-rule-packs` — two-tier
injection-site combination contract (hard-error vs warn-and-explain) plus opt-in
remediation, surfaced in the skill's Step 6. See
`openspec/changes/phase-first-rule-packs/`.
