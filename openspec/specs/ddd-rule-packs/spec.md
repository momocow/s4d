# ddd-rule-packs Specification

## Purpose
TBD - created by archiving change s4d-openspec-adopt-plugin. Update Purpose after archive.
## Requirements
### Requirement: Core rule pack

The plugin SHALL ship an always-on `core` rule pack (`assets/rules/core.md`)
whose rules carry stable `CORE-<n>` identifiers and MUST cover, at minimum:
entity equality by identity (CORE-1), value objects immutable/ID-less with
structural equality (CORE-2), aggregate root as sole entry point (CORE-3),
invariants enforced inside the aggregate boundary with one aggregate per
transaction (CORE-4), one repository per aggregate root returning fully hydrated
aggregates (CORE-5), past-tense domain events dispatched post-persistence
(CORE-6), domain layer free of framework/infrastructure dependencies (CORE-7),
and ubiquitous language reflected in code (CORE-8).

#### Scenario: Core pack is framework-agnostic and ID'd
- **WHEN** the `core` pack is read
- **THEN** every rule has a unique `CORE-<n>` id and none of the rules reference
  a specific framework

### Requirement: Framework rule packs

The plugin SHALL ship a `nestjs` framework pack (`assets/rules/frameworks/nestjs.md`)
whose rules carry `NEST-<n>` identifiers. A framework pack MUST be able to ADD
new rules and to REFINE an existing rule, and each REFINE entry MUST name the
rule id it refines. A REFINE target MAY be any active rule id (e.g. `CORE-1` or
`NEST-2`), and each REFINE entry is itself an identified rule so it can be
refined downstream.

#### Scenario: Refinement is traceable
- **WHEN** the `nestjs` pack refines entity equality
- **THEN** the entry references `CORE-1` and carries its own `NEST-<n>` id

#### Scenario: Additive rule
- **WHEN** the `nestjs` pack adds a NestJS-only caveat with no core equivalent
- **THEN** it appears as a new `NEST-<n>` rule that refines nothing

### Requirement: Pack registry

The plugin SHALL provide `assets/registry.yaml` listing each framework pack with
`id`, `label`, `language`, and `requires`. The skill MUST offer the registry's
framework packs for selection and MUST NOT require code changes to add a new pack
beyond a new pack file plus a registry entry. The `core` pack is implicit and
always active.

#### Scenario: New pack is discoverable by data alone
- **WHEN** a new `frameworks/<name>.md` file and matching registry entry are added
- **THEN** the skill offers that pack for selection without any skill-code change

### Requirement: Baked-in rule delivery

Selected rule packs SHALL be copied into the adopter's `schemas/<name>/rules/`
directory (baked in), and the forked schema's instructions MUST reference the
copied `rules/` files so the implement step reads them.

#### Scenario: Rules are self-contained in the adopter repo
- **WHEN** adoption completes
- **THEN** `schemas/<name>/rules/core.md` (and any selected framework packs)
  exist in the adopter repo and are referenced by the apply instruction

