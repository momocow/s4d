## 1. Split the core pack into `rules/core/`

Files grouped by concept, each holding ≥2 related rules (no single-rule files).

- [x] 1.1 Create `assets/rules/core/` and write `model.md` (CORE-1, CORE-2, CORE-11)
- [x] 1.2 Write `aggregates.md` (CORE-3, CORE-4, CORE-9, CORE-10) with the leading
      `<!-- Rule entry format -->` doc comment at its top
- [x] 1.3 Write `lifecycle.md` (CORE-5, CORE-6)
- [x] 1.4 Write `design.md` (CORE-7, CORE-8, CORE-12, CORE-13)
- [x] 1.5 Delete `assets/rules/core.md` and confirm CORE-1..13 all moved verbatim

## 2. Split the nestjs pack into `rules/nestjs/`

- [x] 2.1 Create `assets/rules/nestjs/` and write `aggregate.md` (NEST-1, NEST-7)
- [x] 2.2 Write `persistence.md` (NEST-2, NEST-3, NEST-4, NEST-5, NEST-9)
- [x] 2.3 Write `cqrs.md` (NEST-6, NEST-8, NEST-10)
- [x] 2.4 Delete `assets/rules/frameworks/` (incl. `nestjs.md` and `.gitkeep`)
      and confirm NEST-1..10 all moved verbatim

## 3. Update the registry

- [x] 3.1 Replace `packs[].file: rules/frameworks/nestjs.md` with
      `dir: rules/nestjs` in `assets/registry.yaml`
- [x] 3.2 Update the file's header comment ("Adding a pack = new file + entry")
      to reflect the directory model

## 4. Update the validator

- [x] 4.1 Change `CORE_FILE` to the `rules/core` directory in
      `assets/validate_rules.py`
- [x] 4.2 Read each pack's `dir` (glob `*.md`, sorted) instead of a single
      `file`; aggregate ids across all files per pack
- [x] 4.3 Keep all four checks operating on the combined per-pack id set
      (unique ids, `Refines:` resolves, prefix match, path exists)
- [x] 4.4 Update the module docstring to describe the directory model

## 5. Update the skill and docs

- [x] 5.1 Update `skills/adopt-openspec/SKILL.md` to copy a selected pack's whole
      directory to `schemas/<name>/rules/<pack>/` (keeping marker/idempotency
      semantics)
- [x] 5.2 Update `CLAUDE.md` "How to add a new framework pack" and the assets
      inventory to describe `rules/<pack>/*.md` + registry `dir`

## 6. Verify

- [x] 6.1 Run `python3 assets/validate_rules.py` and confirm it prints `ok`
- [x] 6.2 Diff the rule-id set before/after — MUST be exactly CORE-1..13 and
      NEST-1..10 with unchanged `Refines:` targets
- [x] 6.3 Confirm no stale references to `rules/core.md` or
      `rules/frameworks/` remain (grep the repo)
