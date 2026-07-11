<!--
Delta spec for change restructure-rule-packs-as-folders.
Modifies existing requirements in openspec/specs/ddd-rule-packs/spec.md.
MODIFIED requirements reproduce the full updated content (whole-text replace on archive).
Headers match the existing spec exactly.
-->

## MODIFIED Requirements

### Requirement: Core rule pack

The plugin SHALL ship an always-on `core` rule pack stored as a directory
(`assets/rules/core/`) of one or more `.md` files whose rules carry stable
`CORE-<n>` identifiers and MUST cover, at minimum: entity equality by identity
(CORE-1), value objects immutable/ID-less with structural equality (CORE-2),
aggregate root as sole entry point (CORE-3), invariants enforced inside the
aggregate boundary with one aggregate per transaction (CORE-4), one repository
per aggregate root returning fully hydrated aggregates (CORE-5), past-tense
domain events dispatched post-persistence (CORE-6), domain layer free of
framework/infrastructure dependencies (CORE-7), and ubiquitous language
reflected in code (CORE-8). The pack's rules MAY be split across multiple `.md`
files in the directory; rule ids MUST be unique across the whole directory.

#### Scenario: Core pack is framework-agnostic and ID'd
- **WHEN** the `core` pack directory is read
- **THEN** every rule across its `.md` files has a unique `CORE-<n>` id and none
  of the rules reference a specific framework

#### Scenario: Core rules may span multiple files
- **WHEN** the `core` pack is split into several `.md` files (e.g. by concept)
- **THEN** the pack is validated as the union of those files, and no rule id is
  duplicated across them

### Requirement: Framework rule packs

The plugin SHALL ship a `nestjs` framework pack stored as a directory
(`assets/rules/nestjs/`) of one or more `.md` files whose rules carry `NEST-<n>`
identifiers. A framework pack MUST be able to ADD new rules and to REFINE an
existing rule, and each REFINE entry MUST name the rule id it refines. A REFINE
target MAY be any active rule id (e.g. `CORE-1` or `NEST-2`), and each REFINE
entry is itself an identified rule so it can be refined downstream. A pack's
rules MAY be split across multiple `.md` files in its directory; rule ids MUST
be unique across the whole directory.

#### Scenario: Refinement is traceable
- **WHEN** the `nestjs` pack refines entity equality
- **THEN** the entry references `CORE-1` and carries its own `NEST-<n>` id

#### Scenario: Additive rule
- **WHEN** the `nestjs` pack adds a NestJS-only caveat with no core equivalent
- **THEN** it appears as a new `NEST-<n>` rule that refines nothing

#### Scenario: Framework rules may span multiple files
- **WHEN** the `nestjs` pack is split into several `.md` files (e.g. by concern)
- **THEN** the pack is validated as the union of those files, and every id
  matches the pack's derived `NEST` prefix

### Requirement: Pack registry

The plugin SHALL provide `assets/registry.yaml` listing each framework pack with
`id`, `label`, `language`, `requires`, and a `dir` naming the pack's rules
directory. The skill MUST offer the registry's framework packs for selection and
MUST NOT require code changes to add a new pack beyond a new pack directory plus
a registry entry. The `core` pack is implicit and always active, and is stored
at the `assets/rules/core/` directory.

#### Scenario: New pack is discoverable by data alone
- **WHEN** a new `rules/<name>/` directory and matching registry entry (with its
  `dir`) are added
- **THEN** the skill offers that pack for selection without any skill-code change

### Requirement: Baked-in rule delivery

Selected rule packs SHALL be copied into the adopter's `schemas/<name>/rules/`
directory (baked in), each pack as its own `schemas/<name>/rules/<pack>/`
subdirectory preserving the pack's `.md` files, and the forked schema's
instructions MUST reference the copied `rules/` files so the implement step
reads them.

#### Scenario: Rules are self-contained in the adopter repo
- **WHEN** adoption completes
- **THEN** `schemas/<name>/rules/core/` (and a subdirectory for any selected
  framework pack) exist in the adopter repo with their `.md` files and are
  referenced by the apply instruction
