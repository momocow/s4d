<!--
Raw capture of superpowers:brainstorming output (decision log).
design.md reorganizes this into structured sections; do not duplicate.
-->

# Brainstorm — atomize rules by concept prefix

## Background

DDD rules currently use flat pack-wide prefixes: core rules are `CORE-1..14`,
the nestjs pack is `NEST-1..10`. Several rules bundle multiple normative clauses
into one id (e.g. `CORE-2` = no-identity + immutable + validate-on-construction +
structural-equality; `CORE-6`, `CORE-8`, `CORE-12`, `CORE-4` are similar).

## Problem / goal

A framework pack refines by **rule id**, so a bundled rule can only be refined
as a whole — you cannot refine just "immutable" of `CORE-2`. Bundling blocks
granular refinement and makes future insertion awkward under flat numbering
(inserting a value-object rule means either scattered ids or a full renumber).

Goal: re-key rules by **concept**, one atomic clause per rule, so any single
clause is independently refinable and new rules slot in without renumbering.

## Decision chain

**D1 — Concept prefixes replace flat pack numbering.**
Core rule ids become bare `<CONCEPT>-<n>` (e.g. `ENT-1`, `VO-3`, `AGG-5`).
Framework-pack rule ids become pack-namespaced `<PACK>:<CONCEPT>-<n>`
(e.g. `NEST:ENT-1`, `NEST:REPO-2`). `Refines:` then reads cross-pack naturally:
`NEST:ENT-1` refines `ENT-1`. Rationale: concept is the stable namespace;
pack namespace disambiguates framework rules from the base; numbers stay local
to a concept so insertion never renumbers another concept. Rejected earlier
flat-scheme alternatives (scatter ids / renumber-all) are avoided entirely.

**D2 — Atomize bundled rules.**
Split every multi-clause rule into single-clause rules under its concept:
`CORE-2 → VO-1..4`, `CORE-6 → EVT-1..4`, `CORE-8 → LANG-1..3`,
`CORE-12 → CQS-1..3`, `CORE-4 → AGG-2/AGG-4/AGG-5`. Each clause becomes
independently refinable.

**D3 — Files group prefixes by section; no "same file, same prefix" rule.**
A file may hold several concept sections. Core layout: `model.md` [ENT·VO·SVC],
`aggregates.md` [AGG], `lifecycle.md` [REPO·EVT], `design.md` [DEP·LANG·CQS].
Singleton prefixes (e.g. `SVC` = 1 rule) are acceptable — a prefix is an
extensible namespace, not a file, so one rule in it is not anemic.

**D4 — Add a core `REPO` port/adapter rule.**
The principle "a repository is a domain-layer interface (port) implemented in
infrastructure" exists today only in the nestjs pack (`NEST-3`). Promote it to a
core rule `REPO-2` (dependency-inverted repository); `NEST:REPO-1` then refines
it. This closes a genuine core gap.

**D5 — `INTG` folded away.**
Construction-validity (old `CORE-14`) splits per model — `ENT` (entity) and
`AGG` (aggregate) — and operation-post-conditions folds into `AGG`. No separate
integrity prefix.

**D6 — Validator drops pack-id→prefix derivation.**
New invariants: ids unique globally; every `Refines:` resolves; every
framework-pack id is namespaced `<PACK>:…` (pack id uppercased); core ids are
bare (no namespace). No same-file / same-prefix constraint.

## Design trade-offs / notes

- **One-time rename of every id + every `Refines:` target** — accepted; it is the
  only scheme that makes atomization and future insertion clean.
- **`ddd-rule-packs` main spec** enumerates old `CORE-<n>` ids by number — must be
  reworded to the concept scheme.
- **Rule content is preserved** — atomization splits clauses verbatim; no
  normative meaning changes beyond the new `REPO-2` rule.
