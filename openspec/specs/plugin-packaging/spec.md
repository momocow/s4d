# plugin-packaging Specification

## Purpose
How s4d is packaged as a Claude Code plugin: the `.claude-plugin/plugin.json`
manifest that makes the repo loadable, and the DDD asset library layout under
`assets/` (registry, rule packs, templates, instruction snippets) that the
`adopt-openspec` skill copies from, resolved via `${CLAUDE_PLUGIN_ROOT}`.
## Requirements
### Requirement: Claude Code plugin manifest

The repository SHALL be a valid Claude Code plugin: it MUST contain a
`.claude-plugin/plugin.json` manifest whose field set conforms to the current
Claude Code plugin specification (at minimum a name and version), and the plugin
MUST be discoverable/loadable by Claude Code.

#### Scenario: Plugin loads
- **WHEN** the repository is loaded as a Claude Code plugin
- **THEN** the manifest parses without error and the `adopt-openspec` skill
  is listed as an available skill

#### Scenario: Manifest field set is current
- **WHEN** the manifest is authored
- **THEN** its fields are validated against current Claude Code plugin docs
  (not assumed from memory)

### Requirement: DDD asset library layout

The plugin SHALL ship a DDD asset library under `assets/` containing
`registry.yaml`, DDD template fragments under `templates/`, rule packs under
`rules/` (`core.md` and `frameworks/*.md`), and instruction snippets under
`instructions/`. Assets MUST be resolvable at runtime via
`${CLAUDE_PLUGIN_ROOT}`.

#### Scenario: Skill resolves assets
- **WHEN** the skill needs a rule pack or template fragment
- **THEN** it reads it from `${CLAUDE_PLUGIN_ROOT}/assets/...` and the file exists

### Requirement: Fold legacy stub into assets

The pre-existing `src/` stub (`schema.yaml`, `templates/design.md`) SHALL be
folded into the `assets/` library and MUST NOT remain as a stray top-level
`src/` schema stub after this change.

#### Scenario: No stray stub
- **WHEN** the change is complete
- **THEN** there is no `src/schema.yaml` stub and its intent is represented in
  `assets/`

