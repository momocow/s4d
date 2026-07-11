## Context

The DDD rule packs ship as single files: `assets/rules/core.md` (mandatory
`CORE-*`, now 13 rules) and `assets/rules/frameworks/nestjs.md` (opt-in
`NEST-*`, 10 rules). Three consumers hard-code single-file paths:

- `assets/validate_rules.py` — `CORE_FILE = rules/core.md`; each framework pack
  read via `registry.yaml`'s `file:` field.
- `assets/registry.yaml` — `packs[].file`.
- `skills/adopt-openspec/SKILL.md` — copies each pack file into the adopter's
  `schemas/<name>/rules/`.

As packs grow, one file per pack is hard to edit and review. The goal is to let
a pack's rules span multiple `.md` files, grouped as a folder per pack.

Rules are keyed by stable ids (`CORE-<n>`, `NEST-<n>`), so file boundaries carry
no meaning — only the id set per pack matters. This makes a folder-of-files
layout safe: the validator's existing checks (unique ids, `Refines:` resolves,
prefix matches pack id) operate on the union of a directory's files.

## Goals / Non-Goals

**Goals:**
- A pack is a directory; its rules MAY be split across any number of `.md` files.
- Flat `rules/core/` and `rules/nestjs/` layout (drop `frameworks/`).
- Split the two existing packs along conceptual seams (exercise the capability).
- Keep `validate_rules.py` green (`ok`) with checks unchanged in meaning.
- Keep `adopt-openspec` idempotent and marker-scoped.

**Non-Goals:**
- No changes to rule ids, rule text, or `Refines:` relationships.
- No back-compat shim for the old `file:` registry field.
- No change to the `requires:` placeholder or dependency resolution.
- No new rules and no strategic-DDD content.

## Decisions

### D1: Flat `rules/<pack>/` folders
- **Choice:** `rules/core/` and `rules/nestjs/` as siblings; remove the
  `frameworks/` intermediate directory.
- **Rationale:** matches the requested layout; core and framework packs become
  peer self-describing folders. The registry already separates core (implicit)
  from framework packs (listed), so `frameworks/` adds no information.
- **Alternative considered:** keep `rules/frameworks/nestjs/`. Rejected — extra
  nesting with no payoff and not what was requested.

### D2: A pack is a directory globbed for `*.md`
- **Choice:** the validator reads every `*.md` in a pack directory (sorted for
  deterministic output) and aggregates ids across all files; the registry
  replaces `file:` with `dir:`; core's hard-coded path becomes `rules/core`.
- **Rationale:** minimal, order-independent generalization of file → directory;
  all four checks already work on a combined id set.
- **Alternative considered:** an explicit ordered `files:` list per pack.
  Rejected — order is irrelevant for id-keyed rules, and a glob needs no
  maintenance as files are added.

### D3: Split existing content now (Option B), grouped to avoid single-rule files
- **Choice:** relocate AND split both packs by concept, consolidating so every
  file holds a cohesive group of ≥2 related rules (no single-rule files). Final
  file mapping:
  - `rules/core/`: `model.md` (CORE-1, CORE-2, CORE-11),
    `aggregates.md` (CORE-3, CORE-4, CORE-9, CORE-10),
    `lifecycle.md` (CORE-5, CORE-6),
    `design.md` (CORE-7, CORE-8, CORE-12, CORE-13).
    The `<!-- Rule entry format -->` doc comment sits atop `aggregates.md`
    (first read in sorted glob order).
  - `rules/nestjs/`: `aggregate.md` (NEST-1, NEST-7),
    `persistence.md` (NEST-2, NEST-3, NEST-4, NEST-5, NEST-9),
    `cqrs.md` (NEST-6, NEST-8, NEST-10).
- **Rationale:** the request's intent is manageability; core at 13 rules is the
  motivator. Files are grouped by DDD concept and kept non-anemic — a rule file
  should read as a coherent cluster, not a one-line stub.
- **Alternatives considered:** (a) relocate only (`core/core.md`,
  `nestjs/nestjs.md`) — rejected in favor of a real split. (b) per-file/per-concept
  ID prefixes (one distinct prefix per file) — rejected; the flat `CORE-*`/`NEST-*`
  pack prefixes are kept, so file boundaries carry no id-namespace meaning and
  ids stay `CORE-1..13` / `NEST-1..10`.

### D4: `adopt-openspec` copies the whole pack directory
- **Choice:** copy a selected pack's entire directory to
  `schemas/<name>/rules/<pack>/`; per-file marker regions and re-run refresh
  semantics unchanged.
- **Rationale:** preserves the skill's idempotent, marker-scoped contract while
  generalizing file → directory.
- **Alternative considered:** concatenate a pack's files into one file on copy.
  Rejected — loses the split in the adopter and complicates idempotent refresh.

## Risks / Trade-offs

- [Risk] A rule lands in the wrong split file or an id is dropped during the
  move → Mitigation: `validate_rules.py` fails loudly on duplicate/missing ids
  and unresolved `Refines:`; diff the full id set before/after (must be
  identical: CORE-1..13, NEST-1..10).
- [Risk] The `<!-- Rule entry format -->` comment gets parsed as a rule →
  Mitigation: the validator only matches `### <ID>:` headers and skips leading
  comment lines; keep the comment as the file's leading block.
- [Trade-off] `dir:` is a breaking registry change with no `file:` fallback →
  Accepted: the plugin is young, only one framework pack exists, single clean cut.
- [Trade-off] Larger diff than a pure move → Accepted: one-time cost, and it
  produces the reference example the change is meant to enable.

## Migration Plan

Internal repo refactor — no deployment/runtime surface.
1. Create `rules/core/` and `rules/nestjs/`; write the split files per D3.
2. Delete `rules/core.md` and `rules/frameworks/` (incl. `.gitkeep`).
3. Update `registry.yaml` (`file:` → `dir: rules/nestjs`).
4. Update `validate_rules.py` (core path → dir; per-pack directory glob).
5. Update `SKILL.md` copy step and `CLAUDE.md` docs.
6. Run `python3 assets/validate_rules.py` → must print `ok`.
Rollback: revert the change commit(s); no external state to unwind.

## Open Questions

None — layout (D1), directory model (D2), split mapping (D3), and copy
semantics (D4) are all settled.
