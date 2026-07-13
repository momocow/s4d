## 1. Restructure core rule files (content-preserving relocation)

- [x] 1.1 Create `assets/rules/core/modeling/` and `assets/rules/core/implementation/`.
- [x] 1.2 Write `modeling/language.md` (LANG-1, LANG-2, LANG-3, ACL-1), `modeling/tactical.md` (ENT-1, ENT-2, VO-1, VO-2, VO-3, VO-4, SVC-1), `modeling/aggregates.md` (AGG-1, AGG-2, AGG-3, AGG-5, AGG-6, AGG-7), `modeling/events.md` (EVT-1, EVT-2, EVT-4, EVT-5), `modeling/repositories.md` (REPO-1), `modeling/coupling.md` (DEP-2) — copying rule text verbatim from the current files.
- [x] 1.3 Write `implementation/layering.md` (DEP-1, REPO-2) and `implementation/behavior.md` (CQS-1, CQS-2, CQS-3, EVT-3, AGG-4) — verbatim.
- [x] 1.4 Add the missing `- **Check:**` to `VO-3` to match `ENT-2`/`AGG-3`: *a value-object constructor or factory that assigns its fields with no validation guard → warn* (non-normative signal; MUST clause unchanged).
- [x] 1.5 Add a required `- **Severity:** error | warn | info` line to **every** rule (30) per the reviewed D8 assignment in design.md — error: VO-2, EVT-2, DEP-1, REPO-2, AGG-6; warn: AGG-5, ENT-2, AGG-3, AGG-4, SVC-1, EVT-5, LANG-1, LANG-2, DEP-2, ACL-1, CQS-1, CQS-3, VO-3; info: ENT-1, VO-1, VO-4, AGG-1, AGG-2, AGG-7, REPO-1, EVT-1, EVT-3, EVT-4, LANG-3, CQS-2.
- [x] 1.6 Update the rule-entry-format doc comment (currently atop `aggregates.md`; preserve it at the top of `modeling/aggregates.md`) to document the required `Severity` field.
- [x] 1.7 Delete the old flat files: `assets/rules/core/{design,model,aggregates,lifecycle}.md`.
- [x] 1.8 Verify all 30 ids are present exactly once across the new tree, each with exactly one added `Severity` line and no other wording change beyond the VO-3 `Check:` (diff extracted id set against pre-change; grep that every rule has a `Severity:` from the allowed set).

## 2. Make rule discovery recursive + validate severity

- [x] 2.1 In `assets/validate_rules.py`, change core rule-file discovery from non-recursive `glob("*.md")` to recursive (e.g. `rglob("*.md")`), keeping deterministic sorted order.
- [x] 2.2 Add a check: every rule (core + framework) MUST declare a `- **Severity:**` whose value is one of `error`/`warn`/`info`; a missing or invalid severity is a `violation:` line.
- [x] 2.3 Update the module docstring's `rules/core/*.md` description to reflect the nested phase-first layout and the required `Severity` field.
- [x] 2.4 Assign severities to the 19 framework-pack (`nestjs`) rules by the same principle — `error` for domain-purity import violations with reliable checks (`NEST:AGG-1`, `NEST:REPO-2`), `warn` for heuristic-check rules, `info` for no-check rules — since the validator now enforces severity on every rule.
- [x] 2.5 Run `python3 assets/validate_rules.py`; confirm it prints `ok` (unique ids across the tree, all `Refines:` targets resolve, framework ids namespaced, every rule has a valid severity).

## 3. Update instruction snippets for per-phase referencing

- [x] 3.1 `assets/instructions/design.snippet.md`: instruct the author to read `rules/core/modeling/*.md` (framework-agnostic modeling rules), aligning names with the `## Ubiquitous Language` glossary. (Fixes "design never consults rules.")
- [x] 3.2 `assets/instructions/apply.snippet.md`: reference `rules/core/modeling/*.md` + `rules/core/implementation/*.md` + each framework pack `rules/<pack>/*.md`.
- [x] 3.3 `assets/instructions/verify.snippet.md`: render every active rule id (with its severity) across modeling + implementation + selected packs; make it **severity-gated** — `error`-severity violations block verify, `warn`/`info` are advisory; keep the corrected `DEP-1` / `VO-2` ids.

## 4. Update the skill's copy + report + remediation behavior

- [x] 4.1 `skills/adopt-openspec/SKILL.md` Step 5: keep the plain directory copy of `core` into `schemas/<name>/rules/core/`, preserving the `modeling/` and `implementation/` subfolders (no clean-replace needed — unpublished, no flat forks exist).
- [x] 4.2 `SKILL.md` asset list + Step 3/4: reflect that `design` references `rules/core/modeling/` while `apply`/`verify` reference the full set.
- [x] 4.3 `SKILL.md` Step 6: add the injection-site combination contract — hard-error the structurally-impossible combinations, warn-and-explain the degenerate-but-runnable ones, and surface the classification in the run report.
- [x] 4.4 `SKILL.md` Step 6: add the **opt-in remediation** — when a warn is caused by a missing artifact and the adopter explicitly requests a fix (`--fix`/confirm), scaffold the missing artifact (template file + `schema.yaml` entry with the s4d snippet for design/specs; instruction for apply/verify). Never automatic.

## 5. Update docs

- [x] 5.1 `CLAUDE.md`: update the rule-pack layout description (`assets/rules/core/` now `modeling/` + `implementation/`) and the "How to add a new framework pack" guidance (packs stay flat; core is phase-split).
- [x] 5.2 Reconcile `todo.md` items 2 & 3 to point at this change.

## 6. Verify end-to-end

- [ ] 6.1 `python3 assets/validate_rules.py` prints `ok`.
- [ ] 6.2 Fork a throwaway base schema in a scratch OpenSpec dir, run the adopt flow (or simulate Step 5 copy), and confirm: `rules/core/modeling/` + `implementation/` land in the fork; `design` instruction references modeling only; `apply`/`verify` reference all.
- [ ] 6.3 `openspec schema validate <name>` on the fork reports its result.
- [ ] 6.4 Run `openspec validate --change phase-first-rule-packs --strict` (or equivalent) to confirm the change's specs parse.
