## Context

`s4d` is currently an OpenSpec schema-authoring scaffold whose active schema is
`superpowers-bridge`. The goal is to bring Domain-Driven Design into OpenSpec
projects: DDD-flavored specs/designs plus DDD implementation rules delivered to
the implement step, with framework-specific rules (NestJS today, others later)
that opt in or out.

Key constraint discovered during brainstorming: **OpenSpec resolves exactly one
active schema per project** (`openspec/config.yaml → schema:`), with **no runtime
composition and no `extends:` inheritance**. The only "build on another schema"
mechanism is `openspec schema fork <source> [name]`, which **copies** a schema
for local customization. DDD therefore cannot be a co-existing schema or a live
overlay — it must be injected into a forked base.

Stakeholders: DDD practitioners adopting OpenSpec (adopters run the skill once at
setup); this repo's maintainers (author/maintain the DDD asset library and packs).

## Goals / Non-Goals

**Goals:**
- Ship a Claude Code plugin whose `adopt-openspec` skill forks a user-chosen
  base schema (default new name `s4d`) and bakes in a DDD layer.
- DDD-flavored `design`/`spec` template sections (ubiquitous language, bounded
  contexts, aggregates/entities/value-objects/domain-events).
- A rule-pack system: always-on `core` (CORE-*) + opt-in framework packs
  (NEST-*, future), additive **and** refineable, discoverable via a registry.
- Rules baked in (copied) to the adopter repo; idempotent re-run.
- Advisory DDD-conformance section injected into the forked schema's verify step.
- Extensible: adding a framework/language pack is a file drop + registry entry.

**Non-Goals:**
- Runtime schema composition or a live-updating central rule dependency (rejected;
  baked-in copy chosen).
- Hard/automated enforcement of DDD rules (conformance is advisory only).
- Authoring a full workflow spine of our own (we fork whatever base the adopter
  picks; we do not re-implement brainstorm→…→retrospective).
- Shipping non-NestJS framework packs in this change (registry is built to accept
  them; only `core` + `nestjs` ship now).

## Decisions

### D1: Deliver DDD as a plugin (skill + asset library), not a schema
- **Choice:** A Claude Code plugin with `skills/adopt-openspec/SKILL.md` and
  an `assets/` DDD library the skill copies from.
- **Rationale:** OpenSpec has no composition/inheritance; a skill that forks any
  base and injects DDD composes with all bases and rides current upstream.
- **Alternatives considered:** Standalone DDD schema (freezes a spine copy, locks
  a base) — rejected. Overlay on superpowers-bridge (no runtime overlay exists) —
  rejected.

### D2: Fork the adopter-chosen base at adoption time
- **Choice:** Skill prompts for base (`openspec schemas`), runs
  `openspec schema fork <base> <name>`, then patches the fork.
- **Rationale:** "Works with others" = derive-by-fork, the only supported path.
- **Alternatives:** Hard-code superpowers-bridge — rejected (Superpowers lock-in).

### D3: Baked-in (copied) rule packs
- **Choice:** Copy `core` + selected `frameworks/*.md` into
  `schemas/<name>/rules/`. Updates = re-run the skill.
- **Rationale:** Self-contained, editable, offline, no version-compat surface.
- **Alternatives:** Referenced central pack (npm/plugin) — rejected (dependency +
  harder local customization).

### D4: Rule IDs and additive+refine semantics
- **Choice:** Per-pack ID namespaces (`CORE-1…`, `NEST-1…`). Packs may ADD rules
  and REFINE **any active rule ID**. Each REFINE entry is itself an ID'd rule, so
  refinements chain (a future pack can `REFINE CORE-1` or `REFINE NEST-1`).
- **Rationale:** Stable IDs make refinements traceable, not silent; chainable
  refinement supports future language/framework layering.
- **Alternatives:** Additive-only (can't say "do the core rule THIS way in
  NestJS") — rejected during brainstorming.

### D5: Marker-region injection + idempotent re-run
- **Choice:** Inject DDD template sections and instruction snippets inside
  `<!-- s4d:begin --> … <!-- s4d:end -->` regions. Re-run overwrites only
  s4d-managed regions and rule files, adds newly selected packs, and never edits
  outside markers or touches adopter changes.
- **Rationale:** Deterministic, non-destructive re-sync; lets adopters edit
  freely outside markers.
- **Alternatives:** Full-file overwrite (clobbers adopter edits) — rejected.

### D6: Advisory verify conformance
- **Choice:** Inject a verify section that renders the *active* rule IDs as a
  reviewer checklist plus cheap automated warnings (e.g. domain files importing
  framework packages → CORE-7; VO classes with setters → CORE-2). Non-blocking.
- **Rationale:** Automated DDD enforcement is brittle; surface, don't gate.
- **Alternatives:** Hard gate — rejected.

### D7: Registry-driven pack discovery
- **Choice:** `assets/registry.yaml` lists packs: `id`, `label`, `language`,
  `requires`. The skill offers the registry's framework packs for multi-select;
  `core` is implicit/always-on.
- **Rationale:** New pack = one file + one registry entry; no skill code change.

### D8: Schema-name prompt (default `s4d`)
- **Choice:** Skill prompts for the forked schema name, default `s4d`; writes
  `config.yaml → schema: <name>` and validates with `openspec schema validate`.

## Risks / Trade-offs

- [Risk] `plugin.json` / plugin conventions drift from what we assume →
  Mitigation: verify field set against current Claude Code plugin docs before
  authoring the manifest (tracked task).
- [Risk] Forked base schemas differ in structure (spec-driven vs
  superpowers-bridge have different artifacts/instruction files) → Mitigation:
  patch by locating artifacts by id from the forked `schema.yaml`, not by fixed
  paths; skip snippets for artifacts a base lacks and report what was applied.
- [Risk] Automated verify warnings produce false positives → Mitigation: keep
  them advisory, few, and high-signal; everything else is checklist-only.
- [Trade-off] Baked-in copies can go stale vs upstream packs → accepted: re-run
  re-syncs; self-containment outweighs auto-updates for this audience.
- [Trade-off] Marker-region patching is more complex than overwrite → accepted:
  required for non-destructive idempotent re-run.

## Migration Plan

N/A — this change adds a plugin + assets to a greenfield repo with no downstream
consumers and no deployment/endpoint/DB surface. The `src/` stub is folded into
`assets/` (content preserved). Adopter-side effects occur only when a user
explicitly runs the skill in their own repo.

## Open Questions

- ~~Exact `.claude-plugin/plugin.json` field set~~ — RESOLVED: only `name`
  (unique kebab-case, namespaces components) is required; `version`/`description`/
  `author` recommended. Plugin name = `s4d`; skill = `adopt-openspec` (surfaces as
  `s4d:adopt-openspec`, avoiding a doubled prefix).
- Final list of cheap automated verify warnings vs checklist-only rules.
- Whether NestJS persistence caveats (TypeORM/Prisma) belong in the `nestjs` pack
  now or a future `typeorm`/`prisma` pack (registry supports either; leaning
  future pack to keep `nestjs` framework-pure).
