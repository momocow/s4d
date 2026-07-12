# ddd-conformance-verify Specification

## Purpose
The advisory DDD conformance layer the skill injects into a forked schema's
`verify` step: a checklist that reflects the active rule packs, plus cheap
automated warnings for common violations (e.g. a domain file importing a
framework/infra package, a value object exposing a setter). It is advisory —
warnings surface issues without blocking — and degrades gracefully when the base
schema has no `verify` artifact.
## Requirements
### Requirement: Advisory conformance section

When the forked base has a `verify` artifact, the skill SHALL inject a DDD
conformance section into it that renders the *active* rule ids (core + selected
framework packs) as a reviewer checklist. This section MUST be advisory and MUST
NOT turn any DDD rule into a hard gate that blocks verify.

#### Scenario: Checklist reflects active rules
- **WHEN** `core` + `nestjs` are active and verify runs
- **THEN** the conformance section lists the active `CORE-*` and `NEST-*` rules
  as a checklist and the overall verify decision is not blocked by it

#### Scenario: Base without verify
- **WHEN** the forked base has no `verify` artifact
- **THEN** no conformance section is injected and the skill reports the skip

### Requirement: Cheap automated warnings

The conformance section SHALL include a small set of high-signal automated
warnings (non-blocking), including at minimum: domain-layer files importing
framework/infrastructure packages flagged against CORE-7, and value-object
classes exposing setters flagged against CORE-2.

#### Scenario: Domain imports framework package
- **WHEN** a file in the domain layer imports a framework package
- **THEN** verify emits a CORE-7 warning that does not block the overall decision

#### Scenario: Value object exposes a setter
- **WHEN** a value-object class defines a setter
- **THEN** verify emits a CORE-2 warning that does not block the overall decision

