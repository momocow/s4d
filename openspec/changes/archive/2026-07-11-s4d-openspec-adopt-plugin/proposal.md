## Why

Teams that practice Domain-Driven Design get no DDD-specific help from OpenSpec today: specs and designs use generic sections, and the implement step has no encoded DDD rules (entity equality by ID, immutable value objects, aggregate boundaries). OpenSpec also resolves exactly one schema per project with no runtime composition, so DDD guidance can't simply be layered onto an existing schema. We want a reusable, framework-extensible way to bring DDD into any OpenSpec project now, starting with a framework-agnostic core plus opt-in NestJS rules, so DDD projects get consistent modeling vocabulary and enforceable implementation guidance from day one.

## What Changes

**Repository role**
- From: OpenSpec schema-authoring scaffold with a stray `src/schema.yaml` stub.
- To: a Claude Code plugin shipping the `adopt-openspec` skill + a DDD asset library.
- Reason: OpenSpec has no schema composition/inheritance; DDD must be delivered as a fork-and-inject tool, not a co-existing schema.
- Impact: non-breaking (greenfield repo, no downstream consumers yet).

**Adoption model**
- The `adopt-openspec` skill forks a user-chosen base schema (spec-driven / superpowers-bridge / other) under a user-chosen name (default `s4d`), then bakes in DDD: DDD-flavored `design`/`spec` template sections, selected rule packs copied into `schemas/<name>/rules/`, and rule-injection into the `design`/`specs`/`apply`/`verify` instructions.

**DDD rule system**
- Framework-agnostic `core` rules (CORE-*) are always on; framework packs (NEST-*, future) are opt-in via a registry. Packs are additive **and** may refine any active rule ID (traceable refinements). Rules are baked in (copied) to the adopter repo; re-run is idempotent via marker regions.

**Verification**
- verify gains an **advisory** DDD-conformance section (reviewer checklist from active rule IDs + cheap automated warnings), never a hard gate.

## Capabilities

### New Capabilities
- `plugin-packaging`: Claude Code plugin layout and manifest for this repo; folds the `src/` stub into an `assets/` DDD asset library resolvable via `${CLAUDE_PLUGIN_ROOT}`.
- `adoption-skill`: the `adopt-openspec` skill — prompts for base schema, framework packs, and schema name; forks the base; injects the DDD layer; validates; idempotent on re-run.
- `ddd-artifact-templates`: DDD-flavored `design.md` / `spec.md` sections (ubiquitous language, bounded contexts, aggregates/entities/value-objects/domain-events, command→event scenarios) injected inside marker regions.
- `ddd-rule-packs`: the rule-pack system — `core` pack (CORE-*), `nestjs` pack (NEST-*), per-pack ID namespaces, additive+refine semantics, and a `registry.yaml` enabling new framework/language packs.
- `ddd-conformance-verify`: advisory DDD-conformance section injected into the forked schema's verify step (active-rule checklist + cheap warnings, non-blocking).

### Modified Capabilities
<!-- None — greenfield; no existing specs under openspec/specs/. -->

## Impact

- **Code/assets**: new `.claude-plugin/plugin.json`, `skills/adopt-openspec/SKILL.md`, `assets/{registry.yaml, templates/*, rules/*, instructions/*}`; removal/fold of `src/`.
- **Tooling deps**: OpenSpec CLI (`openspec schema fork|validate`, `openspec schemas`); Claude Code plugin system. Superpowers plugin is required only in adopter repos that fork the superpowers-bridge base.
- **Adopter repos**: gain a forked schema carrying baked-in DDD rules; at runtime they use pure OpenSpec (skill not needed after setup).
- **Non-breaking**: this repo has no downstream consumers; the active `superpowers-bridge` schema drives this very change.
