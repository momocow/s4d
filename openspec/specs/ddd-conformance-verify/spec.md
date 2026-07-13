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
framework packs) as a reviewer checklist. Active core ids are the bare
`<CONCEPT>-<n>` rules drawn from both `rules/core/modeling/` and
`rules/core/implementation/`, and active framework-pack ids are namespaced
(`<PACK>:<CONCEPT>-<n>`, e.g. `NEST:REPO-2`). Each rendered rule SHALL carry its
declared **severity** (`error` | `warn` | `info`). The conformance section is
**severity-gated**: a detected violation of an `error`-severity rule MUST fail
(block) the verify phase, while `warn`- and `info`-severity violations are
advisory — reported without blocking. "Detected" means the rule's cheap automated
check fired, or the verify reviewer/subagent judged the rule violated. The section
MUST NOT block on any rule whose severity is `warn` or `info`.

#### Scenario: Checklist reflects active rules
- **WHEN** `core` + `nestjs` are active and verify runs
- **THEN** the conformance section lists the active bare core ids (from modeling
  and implementation) and the `NEST:*` pack ids as a checklist, each annotated with
  its `error`/`warn`/`info` severity

#### Scenario: Error-severity violation blocks verify
- **WHEN** a detected violation is of an `error`-severity rule
- **THEN** the verify phase fails (is blocked) on that violation

#### Scenario: Warn/info violation does not block
- **WHEN** a detected violation is of a `warn`- or `info`-severity rule
- **THEN** verify reports it but the overall verify decision is not blocked by it

#### Scenario: Base without verify
- **WHEN** the forked base has no `verify` artifact
- **THEN** no conformance section is injected and the skill reports the skip

### Requirement: Cheap automated warnings

The conformance section SHALL include a small set of high-signal automated
checks, including at minimum: domain-layer files importing framework/infrastructure
packages flagged against `DEP-1`, and value-object classes exposing setters flagged
against `VO-2`. Whether a fired check blocks verify SHALL be governed by the
flagged rule's severity — `error` blocks, `warn`/`info` are advisory.

#### Scenario: Domain imports framework package
- **WHEN** a file in the domain layer imports a framework package
- **THEN** verify flags it against `DEP-1` and blocks the overall decision if
  `DEP-1` is `error`-severity

#### Scenario: Value object exposes a setter
- **WHEN** a value-object class defines a setter
- **THEN** verify flags it against `VO-2` and blocks the overall decision if
  `VO-2` is `error`-severity

