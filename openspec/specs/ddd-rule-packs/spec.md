# ddd-rule-packs Specification

## Purpose
The DDD rule-pack library the plugin ships: an always-on `core` pack of atomic,
concept-prefixed rules and opt-in per-framework packs whose rules are pack-
namespaced and may refine core rules. This capability defines how packs are
stored (a directory of `.md` files per pack), identified (bare `<CONCEPT>-<n>`
for core, `<PACK>:<CONCEPT>-<n>` for framework packs), registered, and baked into
an adopter repo.
## Requirements
### Requirement: Core rule pack

The plugin SHALL ship an always-on `core` rule pack stored under
`assets/rules/core/` as **phase-first subfolders** of one or more `.md` files:
`rules/core/modeling/` (rules consumed at the design, apply, and verify phases)
and `rules/core/implementation/` (rules consumed only at the apply and verify
phases). Core rules carry stable, bare **concept-prefixed** identifiers of the
form `<CONCEPT>-<n>` (e.g. `ENT-1`, `VO-3`, `AGG-5`), and each rule SHALL state a
single normative clause so any clause can be refined independently. Rule
**content and identifiers are independent of which file or subfolder a rule lives
in** — the split is organizational (by consuming phase), not semantic. The pack
MUST cover, at minimum: entity identity and construction validity (`ENT`),
value-object semantics — no identity, immutable, validate-on-construction,
structural equality (`VO`), aggregate boundary and consistency including
one-aggregate-per-transaction and reference-by-identity (`AGG`), repositories —
one per aggregate root returning hydrated aggregates, and the dependency-inverted
repository port (`REPO`), domain events dispatched post-persistence (`EVT`),
stateless domain services (`SVC`), dependency inversion and low coupling (`DEP`),
ubiquitous language (`LANG`), and command/query separation (`CQS`). Rule ids MUST
be unique across the whole `core` directory tree (all subfolders combined), and
core ids MUST be bare (no pack namespace). Every core rule SHALL declare a
**severity** field valued `error`, `warn`, or `info`; the severity governs whether
a detected violation blocks the verify phase (`error`) or is advisory
(`warn`/`info`).

#### Scenario: Core pack is framework-agnostic and concept-ID'd
- **WHEN** the `core` pack directory tree is read
- **THEN** every rule across its subfolders' `.md` files has a unique bare
  `<CONCEPT>-<n>` id and none of the rules reference a specific framework

#### Scenario: Every rule declares a severity
- **WHEN** any core rule is read
- **THEN** it declares a `Severity:` of `error`, `warn`, or `info`

#### Scenario: Each rule is a single refinable clause
- **WHEN** a core concept bundles several normative clauses (e.g. value objects)
- **THEN** each clause is its own `<CONCEPT>-<n>` rule (e.g. `VO-1`…`VO-4`) so a
  framework pack can refine one clause without refining the others

#### Scenario: Rules are organized by consuming phase
- **WHEN** the `core` tree is inspected
- **THEN** framework-agnostic modeling rules live under `modeling/` and
  implementation-mechanics rules (e.g. `CQS-*`, `REPO-2`, `DEP-1`, `EVT-3`,
  `AGG-4`) live under `implementation/`, and rule ids remain unique across both

### Requirement: Framework rule packs

The plugin SHALL ship a `nestjs` framework pack stored as a directory
(`assets/rules/nestjs/`) of one or more `.md` files whose rules carry
**pack-namespaced concept** identifiers of the form `<PACK>:<CONCEPT>-<n>`
(e.g. `NEST:ENT-1`, `NEST:REPO-2`), where `<PACK>` is the pack's registry `id`
uppercased. A framework pack MUST be able to ADD new rules and to REFINE an
existing rule, and each REFINE entry MUST name the rule id it refines — a bare
core id (e.g. `ENT-1`) or another framework id — and each REFINE entry is itself
an identified rule so it can be refined downstream. A pack's rules MAY be split
across multiple `.md` files in its directory; rule ids MUST be unique across the
directory, and every id MUST be namespaced with the pack's id. Every framework
rule SHALL also declare a **severity** field valued `error`, `warn`, or `info`,
on the same terms as core rules.

#### Scenario: Refinement is traceable
- **WHEN** the `nestjs` pack refines entity equality
- **THEN** the entry is `NEST:ENT-1`, references `ENT-1`, and carries its own id

#### Scenario: Additive rule
- **WHEN** the `nestjs` pack adds a NestJS-only caveat with no core equivalent
- **THEN** it appears as a new `NEST:<CONCEPT>-<n>` rule that refines nothing

#### Scenario: Framework ids are pack-namespaced
- **WHEN** the `nestjs` pack directory is validated
- **THEN** every rule id begins with `NEST:` and no core (bare) id appears there

#### Scenario: Framework rules declare a severity
- **WHEN** any framework-pack rule is read
- **THEN** it declares a `Severity:` of `error`, `warn`, or `info`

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
subdirectory preserving the pack's files and any subfolders; the `core` pack's
`modeling/` and `implementation/` subfolders MUST be preserved. The forked
schema's instructions MUST reference the copied `rules/` files **per phase**: the
`design` instruction MUST reference `rules/core/modeling/`, and the `apply` and
`verify` instructions MUST reference `rules/core/modeling/`,
`rules/core/implementation/`, and every selected framework pack.

#### Scenario: Rules are self-contained in the adopter repo
- **WHEN** adoption completes
- **THEN** `schemas/<name>/rules/core/modeling/`,
  `schemas/<name>/rules/core/implementation/` (and a subdirectory for any selected
  framework pack) exist in the adopter repo with their `.md` files

#### Scenario: Design references modeling only; apply/verify reference all
- **WHEN** the forked schema's instructions are inspected after adoption
- **THEN** the `design` instruction references `rules/core/modeling/` only, while
  `apply` and `verify` reference modeling + implementation + selected packs

