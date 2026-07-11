## 1. Plugin packaging & asset library scaffold

- [ ] 1.1 Confirm the current `.claude-plugin/plugin.json` field set against Claude Code plugin docs; author the manifest (name, version, description, author)
- [ ] 1.2 Create the plugin directory layout: `skills/adopt-openspec/`, `assets/{templates,rules/frameworks,instructions}`
- [ ] 1.3 Fold `src/schema.yaml` + `src/templates/design.md` intent into `assets/` and remove the stray `src/` stub
- [ ] 1.4 Verify the plugin loads and the skill is discoverable in Claude Code

## 2. DDD template fragments

- [ ] 2.1 Author `assets/templates/design.ddd.md` (Ubiquitous Language, Bounded Contexts & Context Map, Domain Model: Aggregates/Entities/Value Objects/Domain Events, Domain vs Application Services, Repositories-per-aggregate) wrapped in `s4d:begin/end` markers
- [ ] 2.2 Author `assets/templates/spec.ddd.md` (aggregate-behavior requirements, `WHEN <command> THEN <event/state>` scenario guidance preserving level-4 `#### Scenario:`, glossary-name rule) in markers

## 3. Rule packs & registry

- [ ] 3.1 Author `assets/rules/core.md` with CORE-1..CORE-8 (stable ids, framework-agnostic)
- [ ] 3.2 Author `assets/rules/frameworks/nestjs.md` with NEST-* rules using ADD + REFINE, each REFINE naming a valid rule id
- [ ] 3.3 Author `assets/registry.yaml` (per-pack `id`, `label`, `language`, `requires`; `core` implicit)
- [ ] 3.4 Add a lightweight validation that REFINE targets resolve to existing rule ids and pack ids are unique

## 4. Instruction snippets

- [ ] 4.1 Author `assets/instructions/{design,specs}.snippet.md` (reference the injected DDD template sections)
- [ ] 4.2 Author `assets/instructions/apply.snippet.md` (implement step reads `rules/` core + selected packs)
- [ ] 4.3 Author `assets/instructions/verify.snippet.md` (advisory conformance: active-rule checklist + CORE-7/CORE-2 cheap warnings, non-blocking)

## 5. adopt-openspec skill

- [ ] 5.1 Author `SKILL.md` frontmatter + flow: prompt base schema (`openspec schemas`), framework packs (from registry), schema name (default `s4d`)
- [ ] 5.2 Implement fork step: `openspec schema fork <base> <name>`; locate artifacts by id from the forked `schema.yaml` (not fixed paths)
- [ ] 5.3 Implement marker-region injection for design/spec templates + design/specs/apply/verify instructions; skip + report artifacts the base lacks
- [ ] 5.4 Implement baked-in rule copy into `schemas/<name>/rules/` (core + selected packs)
- [ ] 5.5 Implement idempotent re-run (replace in-marker regions, add newly selected packs, never duplicate or touch outside markers/adopter changes)
- [ ] 5.6 Set `config.yaml → schema: <name>` and run `openspec schema validate <name>` as final step

## 6. End-to-end verification

- [ ] 6.1 Fixture run: adopt into a throwaway repo forking `spec-driven`, core only → `openspec schema validate` passes, DDD sections + `rules/core.md` present
- [ ] 6.2 Fixture run: adopt forking `superpowers-bridge` with `nestjs` selected → validate passes, verify conformance section present, NEST refinements reference valid ids
- [ ] 6.3 Re-run idempotency test: second run produces no duplicate marker regions; adding a pack injects it without disturbing prior content
- [ ] 6.4 Update repo `README.md`/`CLAUDE.md` to document the plugin, the skill, and how to add a new framework pack
