# Restructure Rule Packs as Folders — Implementation Plan

> **For agentic workers:** Use superpowers:subagent-driven-development to
> implement this plan task-by-task. Authored directly (not via an interactive
> writing-plans session) to keep the `/opsx:propose` one-shot flow moving; it
> follows writing-plans principles — micro-steps, exact paths, a verification
> gate, and commit points.

**Goal:** Store each DDD rule pack as a folder of `.md` files
(`rules/core/*.md`, `rules/nestjs/*.md`) instead of a single file, without
changing any rule id, text, or `Refines:` relationship.

**Architecture:** A pack becomes a directory globbed for `*.md`; the validator
aggregates rule ids across a pack's files; the registry names each pack's `dir`;
the adopt skill copies a pack directory into `schemas/<name>/rules/<pack>/`.

**Tech Stack:** Markdown rule files, `assets/registry.yaml`, Python 3
(`assets/validate_rules.py`, stdlib + `yaml`), the `adopt-openspec` skill.

**Invariant to preserve (check after every task):** the full id set stays
exactly `CORE-1..13` + `NEST-1..10`, and `validate_rules.py` prints `ok`.

---

## Task 1: Split the core pack into `rules/core/`

- [ ] **Step 1:** `mkdir -p assets/rules/core`.
- [ ] **Step 2:** Move CORE rules verbatim into concept files: `entities.md`
      (CORE-1), `value-objects.md` (CORE-2), `aggregates.md`
      (CORE-3, CORE-4, CORE-9, CORE-10), `repositories.md` (CORE-5),
      `events.md` (CORE-6), `dependencies.md` (CORE-7, CORE-13),
      `language.md` (CORE-8), `services.md` (CORE-11), `operations.md` (CORE-12).
      Copy each `### CORE-<n>:` block unchanged (Rule/Refines/Check lines intact).
- [ ] **Step 3:** Put the `<!-- Rule entry format -->` doc comment at the top of
      `entities.md` (globs first alphabetically) so it stays before any rule.
- [ ] **Step 4:** `git rm assets/rules/core.md`.
- [ ] **Step 5:** `grep -rhoE '^### CORE-[0-9]+' assets/rules/core | sort -uV` →
      confirm exactly CORE-1..13, no dups.

## Task 2: Split the nestjs pack into `rules/nestjs/`

- [ ] **Step 1:** `mkdir -p assets/rules/nestjs`.
- [ ] **Step 2:** Move NEST rules verbatim: `aggregate.md` (NEST-1, NEST-7),
      `persistence.md` (NEST-2, NEST-3, NEST-4, NEST-5, NEST-9), `cqrs.md`
      (NEST-8), `events.md` (NEST-6, NEST-10).
- [ ] **Step 3:** `git rm -r assets/rules/frameworks` (removes `nestjs.md` and
      `frameworks/.gitkeep`).
- [ ] **Step 4:** `grep -rhoE '^### NEST-[0-9]+' assets/rules/nestjs | sort -uV`
      → confirm exactly NEST-1..10, no dups.

## Task 3: Update the registry

- [ ] **Step 1:** In `assets/registry.yaml`, replace `file: rules/frameworks/nestjs.md`
      with `dir: rules/nestjs` on the `nestjs` pack.
- [ ] **Step 2:** Update the header comment from "new file + entry here" to
      "new pack directory + entry here".

## Task 4: Update the validator (`assets/validate_rules.py`)

- [ ] **Step 1:** Point core at the directory: `CORE_DIR = ASSETS_DIR / "rules" / "core"`.
- [ ] **Step 2:** Add a helper that returns the sorted `*.md` files of a
      directory; parse ids/refines across all of them (reuse `parse_ids` /
      `parse_refines` per file, concatenate results).
- [ ] **Step 3:** For core, register ids from every file in `CORE_DIR`; error if
      the directory is missing or empty.
- [ ] **Step 4:** For each registry pack, read `pack["dir"]` (not `file`), resolve
      under `ASSETS_DIR`, error if the directory is missing/empty, then run the
      prefix check on every id found across its files.
- [ ] **Step 5:** Keep checks 2 (unique ids) and 3 (`Refines:` resolves) operating
      on the combined set; update the module docstring to the directory model.
- [ ] **Step 6:** `python3 assets/validate_rules.py` → must print `ok`.

## Task 5: Update the skill and docs

- [ ] **Step 1:** In `skills/adopt-openspec/SKILL.md`, change the rule-pack copy
      step to copy a selected pack's whole directory into
      `schemas/<name>/rules/<pack>/` (core always; each selected framework pack),
      preserving per-file marker regions and idempotent-refresh semantics.
- [ ] **Step 2:** In `CLAUDE.md`, update "How to add a new framework pack" (pack =
      `rules/<name>/*.md` + registry `dir`) and the assets inventory bullets that
      name `rules/core.md` / `rules/frameworks/<id>.md`.

## Task 6: Verify and commit

- [ ] **Step 1:** `python3 assets/validate_rules.py` → `ok`.
- [ ] **Step 2:** `grep -rn 'rules/core\.md\|rules/frameworks' assets skills CLAUDE.md`
      → no stale references remain.
- [ ] **Step 3:** Commit with gitmoji (e.g. `♻️ Restructure rule packs as
      per-pack folders`), one atomic commit for the refactor.
