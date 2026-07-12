## 1. Rewrite core rules with concept prefixes (atomized)

Follow the id mapping in design.md §D2. Split clauses verbatim; add `REPO-2`.

- [ ] 1.1 `model.md` — ENT (ENT-1 identity, ENT-2 construction-validity), VO
      (VO-1..4 from CORE-2), SVC (SVC-1). Keep the `<!-- Rule entry format -->`
      comment; update its example to `<CONCEPT>-<n>`.
- [ ] 1.2 `aggregates.md` — AGG-1..7 (from CORE-3, CORE-4 split, CORE-9, CORE-10,
      CORE-14 aggregate part)
- [ ] 1.3 `lifecycle.md` — REPO (REPO-1 from CORE-5, REPO-2 new dependency-
      inverted repository port), EVT (EVT-1..4 from CORE-6 split)
- [ ] 1.4 `design.md` — DEP (DEP-1 from CORE-7, DEP-2 from CORE-13), LANG
      (LANG-1..3 from CORE-8 split), CQS (CQS-1..3 from CORE-12 split)
- [ ] 1.5 Confirm 28 unique bare `<CONCEPT>-<n>` ids, no `CORE-` remaining

## 2. Rewrite nestjs rules with `NEST:` namespace

Follow design.md §D3. Update every `Refines:` target to the new core ids.

- [ ] 2.1 `aggregate.md` — NEST:ENT-1 (→ENT-1), NEST:AGG-1 (→DEP-1)
- [ ] 2.2 `persistence.md` — NEST:PERS-1/2 (→DEP-1), NEST:REPO-1/2 (→REPO-2),
      NEST:VO-1 (→VO-2), NEST:DI-1 (→none), NEST:UOW-1 (→AGG-5)
- [ ] 2.3 `cqrs.md` — NEST:CQRS-1 (→REPO-1), NEST:EVT-1 (→EVT-3), NEST:EVT-2 (→AGG-7)
- [ ] 2.4 Confirm every nestjs id is namespaced `NEST:` and no `NEST-<n>` remains

## 3. Update the validator

- [ ] 3.1 Widen `ID_HEADER_RE` / `REFINES_RE` to accept an optional `<PACK>:`
      namespace (`^### ((?:[A-Z]+:)?[A-Z]+-\d+):`)
- [ ] 3.2 Remove `expected_prefix`/pack-id derivation and the prefix-match check
- [ ] 3.3 Add invariants: core-dir ids MUST be bare (no `:`); each framework
      pack's ids MUST be namespaced `<PACKID-UPPER>:…`
- [ ] 3.4 Keep unique-ids + `Refines:`-resolve checks; update module docstring

## 4. Update docs

- [ ] 4.1 `CLAUDE.md` — describe the concept-prefix id scheme (core bare,
      framework `<PACK>:<CONCEPT>-<n>`) in the rule-pack sections
- [ ] 4.2 `skills/adopt-openspec/SKILL.md` — fix any `CORE-<n>`/`NEST-<n>` id
      examples

## 5. Verify

- [ ] 5.1 `python3 assets/validate_rules.py` prints `ok`
- [ ] 5.2 40 rule headers total (28 core + 12 nestjs); every `Refines:` resolves
- [ ] 5.3 `grep -rE 'CORE-[0-9]|NEST-[0-9]' assets/rules` returns nothing
