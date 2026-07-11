# CLAUDE.md

Guidance for Claude Code when working in this repository.

## Project overview

`s4d` is currently an **OpenSpec + Superpowers workflow scaffold**. It has no application source code yet — the repo exists to drive spec-driven development through OpenSpec, integrated with the Superpowers skill set via the `superpowers-bridge` schema.

When application code is added, expand this file with its tech stack, build/test commands, and conventions.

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
