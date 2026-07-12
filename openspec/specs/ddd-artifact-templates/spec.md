# ddd-artifact-templates Specification

## Purpose
The DDD template fragments the `adopt-openspec` skill injects into a forked
schema's `design` and `spec` templates so DDD artifacts prompt for the right
content (bounded contexts, aggregates, invariants, ubiquitous language) while
preserving the base OpenSpec format. Fragments are wrapped in s4d-managed marker
regions so re-injection is idempotent (no duplicate regions).
## Requirements
### Requirement: DDD design sections

The `design` template fragment SHALL provide DDD sections covering Bounded
Contexts & Context Map, Domain Model (Aggregates with roots and invariants,
Entities, Value Objects, Domain Events), Domain vs Application Services, and
Repositories-per-aggregate. It SHALL NOT contain the Ubiquitous Language
glossary — the glossary is a durable spec section (see "Ubiquitous Language
glossary is durable"). These sections MUST be injected inside `<!-- s4d:begin -->
… <!-- s4d:end -->` marker regions so they augment (not replace) the base
template's sections.

#### Scenario: Design template augmented
- **WHEN** the skill injects the design fragment into a forked base
- **THEN** the base design sections remain and the DDD sections appear within a
  single marked region

#### Scenario: Glossary is not in the design fragment
- **WHEN** the design fragment is inspected
- **THEN** it contains no Ubiquitous Language glossary section (that lives in the
  spec)

### Requirement: DDD spec framing

The `spec` template fragment SHALL frame requirements as aggregate behaviors and
invariants and MUST guide scenarios into a `WHEN <command> THEN <event/state>`
form while preserving OpenSpec's `#### Scenario:` level-4 format, SHALL require
names to match the Ubiquitous Language glossary, and SHALL inject a durable
`## Ubiquitous Language` section (see "Ubiquitous Language glossary is durable").

#### Scenario: Spec framing preserves OpenSpec format
- **WHEN** the spec fragment is injected
- **THEN** scenarios still use level-4 `#### Scenario:` headers and the DDD
  command→event guidance is present within a marked region

### Requirement: Ubiquitous Language glossary is durable

The Ubiquitous Language glossary SHALL live as a `## Ubiquitous Language`
section (term → definition) in the capability's `spec.md`, beside `## Purpose`,
so it is durable, committed, and queryable — not trapped in the change-scoped,
archived `design.md`. The glossary is scoped per bounded context; where several
capabilities share a context, each capability spec carries the section. Like
`## Purpose`, the section is edited in place and is not carried by OpenSpec's
requirement-delta sync. It is the single source of truth that code identifiers
are checked against (rule `LANG-1`).

#### Scenario: Glossary persists beyond the change
- **WHEN** a change that introduced glossary terms is archived
- **THEN** the `## Ubiquitous Language` section remains in the capability's
  `specs/<cap>/spec.md` (it was never only in `design.md`)

#### Scenario: Glossary is the identifier SSoT
- **WHEN** `LANG-1` conformance is evaluated
- **THEN** code identifiers are checked against the capability spec's
  `## Ubiquitous Language` section for their bounded context

### Requirement: Marker-region injection

Template injection SHALL use `<!-- s4d:begin --> … <!-- s4d:end -->` markers and
MUST be re-appliable without duplicating regions.

#### Scenario: No duplicate regions on re-inject
- **WHEN** a template already contains an s4d marker region and the fragment is
  injected again
- **THEN** the existing region is replaced in place and no second region is added

