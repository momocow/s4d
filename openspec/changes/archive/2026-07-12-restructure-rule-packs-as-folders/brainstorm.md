<!--
Raw capture of superpowers:brainstorming output (decision log).
Format: background → decision chain → design trade-offs.
design.md reorganizes this into structured sections; do not duplicate.
-->

# Brainstorm — restructure rule packs as folders

## Background

Today the DDD rule packs are single files:

- `assets/rules/core.md` — the mandatory `CORE-*` pack (now 13 rules).
- `assets/rules/frameworks/nestjs.md` — the opt-in `nestjs` pack (10 rules).

Three consumers hard-code these single-file paths:

- `assets/validate_rules.py` — `CORE_FILE = rules/core.md`; each pack read from
  `registry.yaml`'s `file:` field.
- `assets/registry.yaml` — `packs[].file: rules/frameworks/nestjs.md`.
- `skills/adopt-openspec/SKILL.md` — copies each pack file into the adopter.

Both packs have grown (core hit 13 rules across many DDD concepts). A single file
per pack is becoming unwieldy and makes focused edits and review harder.

## Problem / goal

Allow a pack's rules to be **split across multiple `.md` files**, grouped by a
folder per pack. Target layout (from the request):

```
rules/core/*.md
rules/nestjs/*.md
```

## Decision chain

**D1 — Layout: flat `rules/<pack>/` folders.**
Adopt sibling folders `rules/core/` and `rules/nestjs/`, dropping the current
`frameworks/` intermediate directory. Rationale: matches the requested layout
exactly; core and framework packs become peers, each a self-describing folder.
Trade-off: loses the visual "core vs framework" split that `frameworks/` gave —
acceptable, since the registry already distinguishes core (implicit) from
framework packs (listed).

**D2 — A pack is a directory, globbed for `*.md`.**
`validate_rules.py` reads every `*.md` in a pack directory (sorted for
deterministic output) and aggregates rule ids across all of them. All existing
checks operate on the combined id set per pack: unique ids, `Refines:` targets
resolve, and every id in the directory matches the pack's derived prefix.
`registry.yaml` replaces `file:` with `dir:` (e.g. `dir: rules/nestjs`). Core's
previously hard-coded path becomes the `rules/core` directory.
Trade-off: `dir:` is a breaking change to the registry field — acceptable, the
plugin is young and this is a clean cut (no back-compat shim for `file:`).

**D3 — Split existing content now (Option B), not just relocate.**
Relocate AND split both packs along conceptual seams so the multi-file capability
is exercised, not merely enabled. Files are grouped so each holds a cohesive
cluster of ≥2 related rules (no single-rule files). Final seams:
- `rules/core/`: `model` (entities, value objects, domain services),
  `aggregates` (root/invariants/reference-by-id/eventual-consistency),
  `lifecycle` (repository, domain events), `design` (dependency inversion,
  ubiquitous language, CQS, standalone classes).
- `rules/nestjs/`: `aggregate`, `persistence`, `cqrs` (CQRS + events).
Rationale: the request's intent is to make large packs manageable; core at 13
rules is the concrete motivator, so demonstrate the split on real content.
Trade-off: larger diff than a pure move, and a rule-to-file mapping must be
chosen — but it's a one-time cost and gives a worked example for future packs.

**D4 — `adopt-openspec` copies the whole pack directory.**
The skill copies a selected pack's entire directory into the adopter rather than
a single file; per-file marker regions and the re-run refresh semantics are
unchanged. Rationale: keeps the skill's contract (idempotent, marker-scoped)
while generalizing file → directory.

## Design trade-offs / notes

- **Ordering independence:** rules are keyed by id (`CORE-<n>`, `NEST-<n>`), so
  file boundaries and glob order never affect meaning. Sorting the glob only
  keeps validator output stable.
- **The `<!-- Rule entry format -->` comment** currently atop `core.md` is
  documentation, not a rule; it moves into one core file (or a short per-folder
  README) — it must not be parsed as a rule (validator already ignores non
  `### <ID>:` lines, and the template comment guard skips leading comments).
- **`requires:` in the registry** stays an unused placeholder — out of scope.
- **Verification stays advisory:** the change is validated by `validate_rules.py`
  printing `ok` and by `openspec schema validate` where relevant.
