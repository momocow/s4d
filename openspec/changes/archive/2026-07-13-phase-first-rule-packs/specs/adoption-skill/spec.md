## ADDED Requirements

### Requirement: Injection-site combination contract

The skill SHALL classify the set of DDD injection sites present in the forked
base (`design` template, `specs` template, and the `design`/`specs`/`apply`/
`verify` instruction fields) into two tiers and act accordingly:

- **Hard error (MUST stop):** the skill MUST NOT proceed when injection is
  structurally impossible — the base has no artifact-by-id model to locate sites
  in, a targeted instruction field is not a YAML block scalar (cannot be spliced),
  or none of the four sites is present.
- **Warn and explain (MUST proceed):** when sites are injectable but the available
  combination yields degenerate DDD, the skill MUST proceed and report the
  consequence rather than refuse — for example, a `design` site without a `specs`
  site (the Ubiquitous Language glossary has no home, so `LANG-1` is inert), or any
  authoring site without an `apply` site (rule packs are copied but never activated
  during implementation).

The governing principle is: forbid only what cannot be correctly executed; warn
about what runs but yields degenerate DDD, because the adopter owns their base
schema. The classification MUST be surfaced in the skill's final run report.

When a warn-tier consequence is caused by a **missing artifact** (the base lacks a
`design`, `specs`, `apply`, or `verify` site), the skill SHALL offer an **opt-in
remediation**: only when the adopter explicitly requests a fix (an interactive
confirmation, or a `--fix` flag on the CLI) does the skill scaffold the missing
artifact so the DDD layer has a home. Scaffolding a template-bearing artifact
(`design`/`specs`) SHALL create the template file carrying the s4d DDD marker
section and register the artifact in `schema.yaml` with an instruction containing
the s4d snippet; scaffolding `apply`/`verify` SHALL add the instruction with the
s4d snippet. Remediation MUST NOT run automatically — absent an explicit request,
the default behavior remains warn-only.

#### Scenario: Structurally impossible injection is rejected
- **WHEN** the chosen base exposes none of the four injection sites (or a targeted
  instruction field is not a block scalar)
- **THEN** the skill stops with a hard error explaining why injection cannot run,
  and does not partially modify the fork

#### Scenario: Degenerate-but-runnable combination proceeds with a warning
- **WHEN** the base has a `design` site but no `specs` site
- **THEN** the skill proceeds and reports that the Ubiquitous Language glossary has
  no home and `LANG-1` is inert, without treating it as an error

#### Scenario: Rules copied but never activated is warned
- **WHEN** authoring sites are present but the base has no `apply` site
- **THEN** the skill proceeds and reports that rule packs are copied into `rules/`
  but no phase activates them during implementation

#### Scenario: Opt-in remediation scaffolds a missing artifact
- **WHEN** the base lacks a `specs` site and the adopter explicitly requests a fix
- **THEN** the skill scaffolds a `specs` artifact — a template file carrying the
  s4d DDD marker section plus a `schema.yaml` entry whose instruction contains the
  s4d snippet — so the DDD layer has a home

#### Scenario: Remediation never runs unrequested
- **WHEN** the base lacks an artifact and the adopter does not request a fix
- **THEN** the skill only warns and explains, and does not scaffold anything

---

## MODIFIED Requirements

### Requirement: Fork and inject

The skill SHALL run `openspec schema fork <base> <name>` in the adopter repo,
then inject the DDD layer into the forked schema: DDD template sections into its
`design`/`spec` templates, selected rule packs copied into
`schemas/<name>/rules/`, and rule-injection snippets into the forked
`design`/`specs`/`apply`/`verify` instructions. The rule-injection snippets MUST
reference the copied rule files **per phase**: the `design` instruction references
the framework-agnostic modeling subset (`rules/core/modeling/`) so the design
phase consults the modeling rules, while the `apply` and `verify` instructions
reference the full set (`rules/core/modeling/` + `rules/core/implementation/` +
every selected framework pack). The skill MUST locate artifacts by id from the
forked `schema.yaml` rather than by fixed paths, and MUST classify absent sites
per the injection-site combination contract (skipping and reporting a single
absent artifact as a warn-tier consequence, not an error).

#### Scenario: Forked schema is produced and valid
- **WHEN** the skill completes against a chosen base
- **THEN** `openspec schema validate <name>` passes and the forked schema
  contains the DDD sections and the selected rule packs

#### Scenario: Design phase consults the modeling rules
- **WHEN** the base has a `design` instruction and injection completes
- **THEN** the `design` instruction references `rules/core/modeling/`, so the
  design phase consults the framework-agnostic modeling rules

#### Scenario: Base missing an artifact
- **WHEN** the base schema has no `verify` artifact
- **THEN** the skill skips the verify snippet and reports that it was skipped as a
  warn-tier consequence, without error
