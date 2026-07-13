# CLAUDE.md

Guidance for Claude Code when working in this repository.

## Project overview

`s4d` is currently an **OpenSpec + Superpowers workflow scaffold**. It has no application source code yet — the repo exists to drive spec-driven development through OpenSpec, integrated with the Superpowers skill set via the `superpowers-bridge` schema.

When application code is added, expand this file with its tech stack, build/test commands, and conventions.

## The `s4d` plugin

This repo also *is* a Claude Code plugin named **`s4d`** (`.claude-plugin/plugin.json`).
Its job: bring a DDD layer into **any** OpenSpec project by forking that project's chosen
base schema and baking DDD templates + rule packs into the fork, rather than imposing a
new schema of its own.

- **Skill:** `skills/adopt-openspec/SKILL.md`, invoked as `s4d:adopt-openspec` (triggers:
  "adopt s4d", "add DDD to openspec", "set up DDD schema"). Safe to re-run — re-running
  only refreshes s4d-managed marker regions and rule-pack files and adds newly selected
  packs; it never touches content outside its markers or the adopter's own artifacts.
- **Assets (source material the skill copies from, resolved via `${CLAUDE_PLUGIN_ROOT}`):**
  - `assets/registry.yaml` — the framework pack registry (id/label/language/requires/dir).
  - `assets/rules/core/{modeling,implementation}/*.md` — the mandatory core rule pack,
    split into **phase-first** subfolders: `modeling/` (consumed at design + apply + verify)
    and `implementation/` (apply + verify only). Bare concept-prefixed ids like `ENT-1`,
    `VO-3`, `AGG-5`; always applied. The `design` instruction references `modeling/` only;
    `apply`/`verify` reference both. Every rule declares a `Severity` (`error`/`warn`/`info`).
  - `assets/rules/<id>/*.md` — opt-in per-framework rule packs, one **flat** folder per pack
    (currently `nestjs`); every pack rule also declares a `Severity`.
  - `assets/templates/design.ddd.md`, `assets/templates/spec.ddd.md` — marker-wrapped DDD
    template fragments injected into the fork's `design`/`specs` templates.
  - `assets/instructions/{design,specs,apply,verify}.snippet.md` — marker-wrapped
    instruction snippets injected into the fork's `schema.yaml` instruction fields.
  - `assets/validate_rules.py` — pre-copy sanity check (unique rule ids across `rules/core/`
    — discovered **recursively** through its `modeling/`+`implementation/` subfolders — plus
    every registered pack directory, every `Refines:` target resolves, every registry `dir`
    exists, core ids are bare and framework-pack ids are namespaced `<PACK>:…`, and every rule
    declares a `Severity` of `error`/`warn`/`info`). Must print `ok` before the skill copies
    any rule pack into an adopter repo.
- **Verification is advisory:** the skill finishes by running
  `openspec schema validate <name>` and reporting the result verbatim, but does not revert
  `openspec/config.yaml` on failure — it surfaces the failure and lets the adopter decide.

### How to add a new framework pack

1. Create the pack's directory `assets/rules/<name>/` and write one or more `.md` files in
   it, each holding one or more `### <PACK>:<CONCEPT>-<n>: <title>` entries (see
   `assets/rules/nestjs/` for the format: `- **Rule:**`, required `- **Severity:** <error |
   warn | info>`, `- **Refines:** <existing-id | none>`, optional `- **Check:**`). Framework
   packs are **flat** folders (only the mandatory `core` pack is phase-split into
   `modeling/`+`implementation/`). A pack's rules MAY be split across several files in the
   directory, grouped by concept, one atomic clause per rule. Rule ids are **concept-prefixed
   and pack-namespaced**: the namespace is the pack's `id` (from the registry entry below)
   uppercased, non-alphanumeric chars stripped, first 4 characters — e.g. pack id `nestjs` →
   `NEST` — so every id reads `NEST:<CONCEPT>-<n>` (e.g. `NEST:ENT-1`). Refine a core rule by
   its bare concept id (e.g. `- **Refines:** ENT-1`). Core rules themselves use bare concept
   prefixes (`ENT-1`, `VO-3`, `AGG-5`, …) with no namespace.
2. Add a matching entry to `assets/registry.yaml` under `packs:`:
   ```yaml
   - id: <name>
     label: "<Human label (language)>"
     language: <language>
     requires: []
     dir: rules/<name>
   ```
3. Run `python3 assets/validate_rules.py` to confirm ids/refines are valid. It must print
   `ok`; any `violation: ...` line (duplicate id, unresolved `Refines:` target, missing
   registry `dir`, a core id that is namespaced, a framework id not namespaced with the
   pack's derived `<PACK>:` prefix, or a rule with a missing/invalid `Severity`) must be fixed before
   the pack is usable — the `adopt-openspec` skill runs this same check before copying any
   rule pack into an adopter repo, and stops if it fails.

## Commits

This repo uses **[gitmoji](https://gitmoji.dev/)**, not Conventional Commits — every commit subject starts with a single emoji signalling intent (e.g. `✨ Add order flow`), with no `feat:`/`fix:` prefix. See the `gitmoji-commit` skill (`.claude/skills/gitmoji-commit/`) for the format and full emoji list.

## OpenSpec

- Active schema: **`superpowers-bridge`** (project-local, at `openspec/schemas/superpowers-bridge/`), configured in `openspec/config.yaml`.
- Workflow artifacts flow: `brainstorm → proposal → design → specs → tasks → plan → verify → retrospective`.
- The apply phase uses git worktrees + subagent-driven-development (bringing TDD and code-review transitively).
- Useful commands: `openspec schemas` (list), `openspec schema which superpowers-bridge` (resolve), `openspec schema validate superpowers-bridge`.
- Change work is driven by the `/opsx:*` commands (`propose`, `apply`, `verify`, `archive`, `sync`, `update`, `explore`).

<!-- Source: superpowers-bridge/templates/adopters/CLAUDE.md.fragment.md -->
<!-- Adapted: command names remapped to those installed by OpenSpec CLI v1.6.0 (propose, apply, archive, explore, sync, update). Upstream /opsx:new, /opsx:ff, /opsx:continue, /opsx:verify are not installed here. -->

## Workflow routing (read on session start)

This repo uses [`superpowers-bridge`](https://github.com/JiangWay/openspec-schemas/tree/main/superpowers-bridge) to bridge OpenSpec and Superpowers. Integration rules (language, artifact paths, PRECHECK) follow that bridge's README; this section is the routing guidance for Claude.

### Entry routing

| Trigger you observe | What to do |
|---|---|
| User starts a narrative "design discussion / let's brainstorm" | Run verbal `superpowers:brainstorming`, but **do NOT** write to `docs/superpowers/specs/`. Once the conversation converges per the 5 criteria below, promote to `/opsx:propose` |
| User invokes `/opsx:propose` directly (one-shot: create change + generate all artifacts) | Follow the schema's flow; artifact instructions inject at each step |
| User explicitly says bug fix / typo / config tweak / doc update | Direct PR — **do NOT** open a change (see skip rules below) |
| User is mid-change | Advance with `/opsx:apply` (implement), `/opsx:update` (revise artifacts), `/opsx:sync` (sync specs), or `/opsx:archive` (finalize) |

### When NOT to use opsx (direct PR)

| Scenario | Direct PR? |
|---|---|
| New feature / new capability / architectural change / breaking change | ❌ Use opsx |
| Bug fix (no contract change) / test backfill / linter tweak / non-breaking upgrade / typo / docs / config value tweak | ✅ Direct PR |

Principle: **process ceremony scales with risk**. External contracts / schema / cross-system integration / compliance → opsx. Otherwise → direct PR.

### Verbal brainstorm → opsx promotion criteria

All 5 must hold before promoting (any missing → keep brainstorming, **never** write to `docs/superpowers/specs/`):

1. **Scope locked** — one sentence describes what's in / out
2. **Major design forks resolved** — alternatives weighed; remaining TBDs have an owner and impact-scope statement
3. **Cross-system dependencies mapped** — ready / mockable / genuinely unknown — pick one per dep
4. **Acceptance criteria stateable** — concrete pass conditions (e.g., `./mvnw clean verify` passes + N deliverables)
5. **Conversation converging** — recent turns are confirmations, not new alternatives

When all 5 hold → proactively suggest "ready to `/opsx:propose`?" — wait for user ack. Never auto-trigger.

### Front-door anti-patterns (don't do)

- Letting brainstorming write to `docs/superpowers/specs/`
- Letting writing-plans write to `docs/superpowers/plans/`
- Promoting to opsx with unresolved blocking TBDs
- Opening a change for bug fix / typo

Full detail: [superpowers-bridge README §Entry & exit gates](https://github.com/JiangWay/openspec-schemas/blob/main/superpowers-bridge/README.md#entry--exit-gates).
