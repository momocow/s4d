# ddd-artifact-templates Specification

## Purpose
The DDD template fragments the `adopt-openspec` skill injects into a forked
schema's `design` and `spec` templates so DDD artifacts prompt for the right
content (bounded contexts, aggregates, invariants, ubiquitous language) while
preserving the base OpenSpec format. Fragments are wrapped in s4d-managed marker
regions so re-injection is idempotent (no duplicate regions).
## Requirements
### Requirement: DDD design sections

The `design` template fragment SHALL provide DDD sections covering Ubiquitous
Language (glossary), Bounded Contexts & Context Map, Domain Model (Aggregates
with roots and invariants, Entities, Value Objects, Domain Events), Domain vs
Application Services, and Repositories-per-aggregate. These sections MUST be
injected inside `<!-- s4d:begin --> … <!-- s4d:end -->` marker regions so they
augment (not replace) the base template's sections.

#### Scenario: Design template augmented
- **WHEN** the skill injects the design fragment into a forked base
- **THEN** the base design sections remain and the DDD sections appear within a
  single marked region

### Requirement: DDD spec framing

The `spec` template fragment SHALL frame requirements as aggregate behaviors and
invariants and MUST guide scenarios into a `WHEN <command> THEN <event/state>`
form while preserving OpenSpec's `#### Scenario:` level-4 format, and SHALL
require names to match the Ubiquitous Language glossary.

#### Scenario: Spec framing preserves OpenSpec format
- **WHEN** the spec fragment is injected
- **THEN** scenarios still use level-4 `#### Scenario:` headers and the DDD
  command→event guidance is present within a marked region

### Requirement: Marker-region injection

Template injection SHALL use `<!-- s4d:begin --> … <!-- s4d:end -->` markers and
MUST be re-appliable without duplicating regions.

#### Scenario: No duplicate regions on re-inject
- **WHEN** a template already contains an s4d marker region and the fragment is
  injected again
- **THEN** the existing region is replaced in place and no second region is added

