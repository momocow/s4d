## Why

The DDD rule packs are single files (`assets/rules/core.md`,
`assets/rules/frameworks/nestjs.md`). Both have grown — core now holds 13 rules
spanning many DDD concepts — so a single file per pack is unwieldy and makes
focused edits and review harder. Splitting a pack across several `.md` files,
grouped by a folder per pack, keeps large packs manageable and gives a clear
place to add rules by concept. Doing it now, while only two packs exist, keeps
the migration small.

## What Changes

**Pack layout**
- From: one file per pack — `rules/core.md`, `rules/frameworks/nestjs.md`.
- To: one folder per pack, split by concept — `rules/core/*.md`,
  `rules/nestjs/*.md` (the `frameworks/` level is removed).
- Reason: allow a pack to be split across multiple files.
- Impact: breaking to the pack file layout and the registry field; internal to
  the plugin, no adopter-facing rule-id changes.

**Registry pack reference**
- From: `packs[].file: rules/frameworks/nestjs.md`.
- To: `packs[].dir: rules/nestjs` (a directory globbed for `*.md`).
- Reason: a pack is now a directory, not a file.
- Impact: breaking to `registry.yaml` schema; no back-compat shim for `file:`.

**Validator**
- From: `validate_rules.py` reads one file per pack (core hard-coded).
- To: reads every `*.md` in a pack directory (sorted) and aggregates rule ids
  across the folder; all existing checks run on the combined per-pack id set.
- Impact: non-breaking to check semantics; must still print `ok`.

**Adoption skill delivery**
- From: copies each pack file to `schemas/<name>/rules/core.md` etc.
- To: copies each selected pack directory to `schemas/<name>/rules/<pack>/`.
- Impact: adopter now receives a rules folder per pack; marker/idempotency
  semantics unchanged.

## Capabilities

### New Capabilities
<!-- none — this restructures existing capabilities -->

### Modified Capabilities
- `ddd-rule-packs`: pack storage changes from a single file to a folder of
  `.md` files per pack; the registry references a `dir` instead of a `file`;
  "add a pack = new pack file + registry entry" becomes "new pack directory +
  registry entry"; baked-in delivery copies a pack directory into
  `schemas/<name>/rules/<pack>/` rather than a single file.

<!--
adoption-skill is NOT listed: its requirement text ("selected rule packs
copied into schemas/<name>/rules/", "rule-pack files") already reads at the
pack/rules-dir level and stays accurate for directories. Only its
implementation (SKILL.md copy step) changes — see Impact.
-->


## Impact

- Files: `assets/rules/core.md` → `assets/rules/core/*.md`;
  `assets/rules/frameworks/nestjs.md` → `assets/rules/nestjs/*.md`;
  `assets/registry.yaml` (`file` → `dir`); `assets/validate_rules.py`
  (directory glob); `skills/adopt-openspec/SKILL.md` (copy directory);
  `CLAUDE.md` ("How to add a new framework pack" docs).
- No change to rule ids, rule text, or `Refines:` relationships.
- Verification: `python3 assets/validate_rules.py` prints `ok`.
