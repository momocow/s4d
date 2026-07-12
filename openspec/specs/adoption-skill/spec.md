# adoption-skill Specification

## Purpose
The `adopt-openspec` skill brings the s4d DDD layer into any OpenSpec project by
forking the project's chosen base schema and baking the DDD layer into the fork —
DDD template sections, selected rule packs, and rule-injection instruction
snippets — then activating the forked schema. It resolves artifacts by id from
the forked `schema.yaml`, is safe to re-run (idempotent within s4d-managed marker
regions and rule-pack files), and treats final schema validation as advisory.
## Requirements
### Requirement: Adoption inputs

The `adopt-openspec` skill SHALL prompt the adopter for (1) a base schema
chosen from `openspec schemas`, (2) zero or more framework packs from the
registry, and (3) a schema name that MUST default to `s4d`. The `core` pack MUST
always be included regardless of framework selection.

#### Scenario: Defaults and core-always-on
- **WHEN** the adopter accepts the default name and selects no framework packs
- **THEN** the skill uses schema name `s4d` and includes the `core` pack only

#### Scenario: Framework selection
- **WHEN** the adopter selects the `nestjs` pack
- **THEN** both `core` and `nestjs` packs are scheduled for injection

### Requirement: Fork and inject

The skill SHALL run `openspec schema fork <base> <name>` in the adopter repo,
then inject the DDD layer into the forked schema: DDD template sections into its
`design`/`spec` templates, selected rule packs copied into
`schemas/<name>/rules/`, and rule-injection snippets into the forked
`design`/`specs`/`apply`/`verify` instructions. The skill MUST locate artifacts
by id from the forked `schema.yaml` rather than by fixed paths, and MUST skip
(and report) snippets for any artifact the base lacks.

#### Scenario: Forked schema is produced and valid
- **WHEN** the skill completes against a chosen base
- **THEN** `openspec schema validate <name>` passes and the forked schema
  contains the DDD sections and the selected rule packs

#### Scenario: Base missing an artifact
- **WHEN** the base schema has no `verify` artifact
- **THEN** the skill skips the verify snippet and reports that it was skipped,
  without error

### Requirement: Activate the forked schema

The skill SHALL set `openspec/config.yaml → schema: <name>` and run
`openspec schema validate <name>` as the final step.

#### Scenario: Config activated
- **WHEN** injection finishes
- **THEN** `config.yaml` names `<name>` as the active schema and validation is
  reported to the adopter

### Requirement: Idempotent re-run

Re-running the skill SHALL be idempotent: it MUST overwrite only s4d-managed
marker regions and rule-pack files, add newly selected packs, and MUST NOT
duplicate marker regions, edit content outside markers, or touch the adopter's
change artifacts.

#### Scenario: Re-run does not duplicate
- **WHEN** the skill is run a second time with the same selections
- **THEN** the forked schema is unchanged except within s4d-managed regions and
  no marker region is duplicated

#### Scenario: Re-run adds a newly selected pack
- **WHEN** the skill is re-run with an additional framework pack selected
- **THEN** the new pack is copied into `rules/` and its snippets injected,
  leaving previously injected content intact

