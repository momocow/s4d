## Why

DDD rules use flat pack-wide ids (`CORE-1..14`, `NEST-1..10`), and several
rules bundle multiple normative clauses into one id (`CORE-2`, `CORE-4`,
`CORE-6`, `CORE-8`, `CORE-12`). A framework pack refines by rule id, so a
bundled rule can only be refined wholesale — you cannot refine just one clause.
Re-keying rules by concept, one atomic clause per rule, makes every clause
independently refinable and lets new rules slot in without renumbering. Doing it
now, while only two packs and ~24 rules exist, keeps the one-time rename small.

## What Changes

**Rule id scheme**
- From: flat pack-wide numbering — `CORE-<n>`, `NEST-<n>`.
- To: concept prefixes — core ids bare `<CONCEPT>-<n>` (`ENT-1`, `VO-3`,
  `AGG-5`); framework ids pack-namespaced `<PACK>:<CONCEPT>-<n>` (`NEST:ENT-1`,
  `NEST:REPO-2`).
- Impact: breaking to every rule id and every `Refines:` target; internal to the
  plugin (no adopter runtime behavior changes).

**Atomization**
- From: bundled rules (e.g. `CORE-2` = 4 clauses in one id).
- To: one atomic clause per rule under its concept prefix (`VO-1..4`, etc.).
- Reason: independent refinement of each clause.

**New core rule**
- Add `REPO-2` — a repository is a domain-layer interface (port) implemented in
  infrastructure (dependency-inverted). Previously only in the nestjs pack
  (`NEST-3`); promoted to core so framework packs refine it.

**Validator**
- From: prefix derived from pack id; pack ids must match the derived prefix.
- To: no prefix derivation. Invariants = ids unique globally · every `Refines:`
  resolves · every framework-pack id is namespaced `<PACK>:…` · core ids are
  bare. No same-file / same-prefix rule (files group prefixes by section).

## Capabilities

### New Capabilities
<!-- none — restructures an existing capability -->

### Modified Capabilities
- `ddd-rule-packs`: rule identifiers move from flat pack numbering to concept
  prefixes (core bare, framework pack-namespaced); bundled rules are atomized to
  one clause per id; a core `REPO` dependency-inversion rule is added; the
  validator enforces namespacing/uniqueness instead of a derived pack prefix.

<!--
adoption-skill not listed: it copies pack directories and references rules/
generically; unaffected by rule-id scheme.
-->

## Impact

- Files: all `assets/rules/core/*.md` and `assets/rules/nestjs/*.md` (rule ids +
  `Refines:` rewritten, bundled rules split, new `REPO-2`); `assets/registry.yaml`
  (comment only — `dir` model unchanged); `assets/validate_rules.py` (id regex +
  new invariants); `CLAUDE.md` (prefix/id conventions); `skills/adopt-openspec/SKILL.md`
  (id examples, if any).
- No change to rule *content* except the split boundaries and the added `REPO-2`.
- Verification: `python3 assets/validate_rules.py` prints `ok`.
