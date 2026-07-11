<!--
Raw capture of superpowers:brainstorming output for the s4d plugin.
Decision-log format: background → decision chain → design → open points.
design.md reorganizes this into structured sections; do not duplicate.
-->

# Brainstorm — s4d DDD plugin for OpenSpec

## Background

The user wants to run OpenSpec while (a) generating **specs and designs in DDD
flavor**, and (b) feeding the **implement step a set of DDD rules** (entity
equality by ID, value objects immutable/ID-less, etc.). Some implementation
rules are **framework-aware** (e.g. NestJS caveats) and must be able to **opt in
or out**. The intended usage: someone starts a new DDD project and chooses a
framework-agnostic flavor, or a NestJS flavor; more frameworks/languages will be
added over time, so framework rules must be **extensible**.

Repo state at start: an OpenSpec schema-authoring scaffold. Active schema is
`superpowers-bridge` (full brainstorm→…→retrospective spine, apply via
worktrees + subagents). A stub existed at `src/schema.yaml`
(`name: s4d`, `description: A DDD practitioner running on top of OpenSpec`) with a
single `design` artifact and a `design.md` template.

## Decision chain

**Q1 — What is s4d, structurally?**
Initially considered a standalone DDD schema vs an overlay on superpowers-bridge.
Investigated OpenSpec's capabilities: `openspec/config.yaml` resolves **exactly
one active schema per project**; there is **no runtime composition/stacking and
no `extends:` inheritance**. The intended "build on another schema" mechanism is
`openspec schema fork <source> [name]` — a **copy**, not a live link.
→ **Decision:** s4d is **not a schema**. It is a **Claude Code plugin** shipping
(1) an adoption-time **skill** that forks a base schema and injects a DDD layer,
and (2) a reusable **DDD asset library** the skill copies from. This composes
with *any* base schema (fork whatever the adopter wants) and rides current
upstream instead of freezing a copy. At runtime the adopter is on pure OpenSpec.

**Q2 — Opt-in/opt-out granularity for framework rules?**
→ **Decision:** **project-level, chosen at adoption time** via the skill. When a
user adopts s4d they pick a base schema + zero-or-more framework packs. Not
per-change. Core requirement is that framework packs are **pluggable/extensible**
(NestJS now; other frameworks/languages later).

**Q3 — What may a framework pack do relative to core rules?**
Considered additive-only vs additive+refine. → **Decision:** **additive +
refine**. Packs may ADD framework caveats AND REFINE a specific core rule when
the framework demands it. Refinements name the rule they refine (traceable, not
silent), so core rules need stable IDs.

**Q4 — Workflow spine / does the schema "work well with others"?**
Resolved by the Q1 finding (no runtime composition). "Working with others" is
achieved by **forking a user-chosen base** (spec-driven / superpowers-bridge /
future), not by co-existing. The skill therefore does not hand-author a spine;
it forks whatever base the adopter selects.

**Q5 — How do rule packs live in the adopter repo after setup?**
Considered baked-in (copied) vs referenced (central installable pack).
→ **Decision:** **baked in (copied)**. The skill copies `core` + selected
framework packs into the adopter's forked schema (`schemas/<name>/rules/`).
Self-contained, editable, offline-friendly, no dependency. Getting new/updated
packs later = **re-run the skill** (idempotent re-sync).

**Q6 — Rule ID scheme.**
→ **Decision:** per-pack ID namespaces: `CORE-1…` in `rules/core.md`,
`NEST-1…` in `rules/frameworks/nestjs.md`. A REFINE target may be **any active
rule ID** (so refinements chain: a future pack can `REFINE CORE-1` OR
`REFINE NEST-1`). Each REFINE entry is itself a rule with its own ID, so it
stays refineable downstream.

**Q7 — Verify conformance strictness.**
→ **Decision:** **advisory, not hard-enforced**. verify.md gains a section that
turns the *active* rule IDs into a reviewer checklist, plus cheap automated
warnings (e.g. domain files importing framework packages → CORE-7 flag; VO
classes with setters → CORE-2 flag). Warnings, not gates — automated DDD
enforcement is too brittle to block on.

**Q8 — Skill naming.**
→ **Decision (refined):** plugin name `s4d`, skill `adopt-openspec`, surfacing as
`s4d:adopt-openspec`. Rationale: Claude Code namespaces a plugin's components with
the plugin name, so the `s4d` origin already comes from the namespace; putting
`s4d-` in the skill name too (`s4d-openspec-adopt`) produced the doubled
`s4d:s4d-openspec-adopt`. Verb `adopt` matches the adoption/adopter vocabulary
used throughout. Siblings become `s4d:adopt-<other-sdd>`. Plugin name `s4d` is a
valid single-segment kebab-case identifier (only `name` is required by the
manifest). (Rejected `openspec-ddd-adopt` — misleads as if originating from
OpenSpec; rejected keeping `s4d-openspec-adopt` — redundant under namespacing.)

**Q9 — Schema name in the adopter repo.**
→ **Decision:** the skill **prompts for the schema name**, defaulting to `s4d`.

**Q10 — This repo's layout.**
→ **Decision:** convert the repo to a **Claude Code plugin layout**; fold the
`src/` stub into `assets/`. Skill reads assets via
`${CLAUDE_PLUGIN_ROOT}/assets/...`.

## Resulting design (validated)

**adopt-openspec skill flow (invoked as `s4d:adopt-openspec`):**
1. Ask which **base schema** to fork (`openspec schemas` → spec-driven /
   superpowers-bridge / other).
2. Ask which **framework packs** to enable (multi-select from `registry.yaml`;
   `core` always on).
3. Ask **schema name** (default `s4d`).
4. `openspec schema fork <base> <name>` in the adopter repo.
5. Inject **DDD sections** into the forked `templates/design.md` & `spec.md`
   inside `<!-- s4d:begin -->…<!-- s4d:end -->` marker regions.
6. Copy `core.md` + selected `frameworks/*.md` into `schemas/<name>/rules/`.
7. Patch the forked `design`, `specs`, `apply`, `verify` **instructions** to
   read `rules/` + the DDD sections.
8. Set `config.yaml → schema: <name>`; run `openspec schema validate <name>`.

**DDD flavor added to planning artifacts:**
- design.md gains: Ubiquitous Language (glossary) · Bounded Contexts & Context
  Map · Domain Model (Aggregates + roots + invariants, Entities, Value Objects,
  Domain Events) · Domain vs Application Services · Repositories-per-aggregate.
- spec.md framing: requirements as aggregate behaviors & invariants; scenarios
  as `WHEN <command> THEN <event/state>`; names match the glossary.

**Rule packs (baked in, additive + refine, stable IDs):**
- `rules/core.md` (always): CORE-1 entity equality by ID; CORE-2 VOs
  immutable/ID-less/structural equality; CORE-3 aggregate root sole entry point;
  CORE-4 invariants inside boundary + one-aggregate-per-transaction; CORE-5
  repository per aggregate root returns full aggregate; CORE-6 past-tense domain
  events dispatched post-persistence; CORE-7 domain layer free of framework/infra
  deps; CORE-8 ubiquitous language in code.
- `rules/frameworks/nestjs.md` (opt-in, TS/NestJS): ADD + REFINE, each REFINE
  naming a rule ID. E.g. REFINE CORE-1 explicit `equals()` (don't rely on ORM
  identity map); REFINE CORE-5 repos as `@Injectable` behind a domain port, no
  ORM types in domain; REFINE CORE-7 keep NestJS decorators off domain classes;
  ADD provider tokens, ACL modules for integration.
- Extensibility: new pack = `frameworks/<name>.md` + a `registry.yaml` entry
  (id, label, language, requires). Skill discovers packs from the registry.

**Plugin repo layout:**
```
.claude-plugin/plugin.json
skills/adopt-openspec/SKILL.md
assets/
  registry.yaml
  templates/{design.ddd.md, spec.ddd.md}   # DDD fragments
  rules/core.md                             # CORE-1..N
  rules/frameworks/nestjs.md                # NEST-1..N
  instructions/{apply,verify,design,specs}.snippet.md
```

## Open points (carried into design/tasks)

- Confirm the exact `.claude-plugin/plugin.json` field set against current
  Claude Code plugin docs (small, known task).
- Exact set of automated (cheap) verify warnings vs checklist-only rules.
- Idempotent re-run semantics: overwrite s4d-managed marker regions and rule
  files, add newly selected packs, never touch adopter changes or edits outside
  markers — confirm marker strategy for the patched instruction files too.

## Acceptance criteria

- Plugin loads in Claude Code (valid manifest; skill discoverable).
- Running `s4d-openspec-adopt` in a sample repo forks a chosen base and produces
  a schema that passes `openspec schema validate <name>`, with DDD sections
  present in templates and the selected rule packs copied into `rules/`.
- Rule packs carry stable IDs (CORE-*/NEST-*); a NestJS REFINE entry references a
  valid core ID.
- Re-run is idempotent (no duplicate marker regions; newly selected packs added).
