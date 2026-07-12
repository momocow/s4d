# Atomize Rules by Concept Prefix — Implementation Plan

> **For agentic workers:** implement task-by-task. Authored directly (not via an
> interactive writing-plans session) to keep the `/opsx:propose` one-shot flow
> moving; follows writing-plans principles — micro-steps, exact paths, a
> verification gate, commit point. The authoritative id mapping is design.md
> §D2 (core) and §D3 (nestjs).

**Goal:** Re-key every DDD rule by concept (core bare `<CONCEPT>-<n>`, framework
`<PACK>:<CONCEPT>-<n>`), atomize bundled rules to one clause each, add the core
`REPO-2` dependency-inversion rule.

**Architecture:** Rule files group concept sections; the validator enforces
namespacing + uniqueness + refines-resolution instead of a derived pack prefix.

**Invariant to preserve:** every old clause maps to exactly one new id per
design.md's tables (28 core + 12 nestjs = 40 rule headers); `validate_rules.py`
prints `ok`.

---

## Task 1: Rewrite core rule files (design.md §D2)

- [ ] **Step 1:** `model.md` — write ENT-1, ENT-2, VO-1..4, SVC-1; move the
      `<!-- Rule entry format -->` comment here (or keep in aggregates.md) with
      its example updated to `<CONCEPT>-<n>`. Copy each clause's text verbatim
      from the current bundled rule.
- [ ] **Step 2:** `aggregates.md` — AGG-1..7. Split CORE-4 into AGG-2 (invariants
      in boundary), AGG-4 (post-conditions), AGG-5 (one-per-transaction); AGG-3 =
      aggregate construction-validity (from CORE-14).
- [ ] **Step 3:** `lifecycle.md` — REPO-1 (from CORE-5), REPO-2 (new: "A
      repository SHALL be declared as an interface (port) in the domain layer and
      implemented in the infrastructure layer; the domain depends only on the
      port."), EVT-1..4 (split CORE-6).
- [ ] **Step 4:** `design.md` — DEP-1 (CORE-7), DEP-2 (CORE-13), LANG-1..3 (split
      CORE-8), CQS-1..3 (split CORE-12).
- [ ] **Step 5:** `grep -rhoE '^### [A-Z]+-[0-9]+' assets/rules/core | sort -u` →
      28 bare ids, no `CORE-`.

## Task 2: Rewrite nestjs rule files (design.md §D3)

- [ ] **Step 1:** `aggregate.md` — NEST:ENT-1 (Refines ENT-1), NEST:AGG-1
      (Refines DEP-1).
- [ ] **Step 2:** `persistence.md` — NEST:PERS-1, NEST:PERS-2 (Refines DEP-1),
      NEST:REPO-1, NEST:REPO-2 (Refines REPO-2), NEST:VO-1 (Refines VO-2),
      NEST:DI-1 (Refines none), NEST:UOW-1 (Refines AGG-5).
- [ ] **Step 3:** `cqrs.md` — NEST:CQRS-1 (Refines REPO-1), NEST:EVT-1 (Refines
      EVT-3), NEST:EVT-2 (Refines AGG-7).
- [ ] **Step 4:** `grep -rhoE '^### NEST:[A-Z]+-[0-9]+' assets/rules/nestjs` →
      12 ids; `grep -rE 'NEST-[0-9]' assets/rules/nestjs` → empty.

## Task 3: Update the validator

- [ ] **Step 1:** widen `ID_HEADER_RE` to `^### ((?:[A-Z]+:)?[A-Z]+-\d+):` and
      `REFINES_RE` similarly.
- [ ] **Step 2:** delete `expected_prefix` + the prefix-match loop.
- [ ] **Step 3:** add: for core-dir ids assert no `:`; for each pack dir assert
      every id starts with `<PACKID.upper()>:`.
- [ ] **Step 4:** keep unique-ids + refines-resolve; refresh the docstring.
- [ ] **Step 5:** `python3 assets/validate_rules.py` → `ok`.

## Task 4: Docs

- [ ] **Step 1:** `CLAUDE.md` — document the concept-prefix scheme + framework
      namespacing in the rule-pack sections and "add a new framework pack" steps.
- [ ] **Step 2:** `skills/adopt-openspec/SKILL.md` — update id examples.

## Task 5: Verify & commit

- [ ] **Step 1:** `validate_rules.py` → `ok`; `grep -rE 'CORE-[0-9]|NEST-[0-9]'
      assets/rules` → empty.
- [ ] **Step 2:** commit (gitmoji `♻️`) — one atomic commit for the re-key.
