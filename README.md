# S4D

$$SDD \times DDD = S4D$$

> **Spec-Driven Development, multiplied by Domain-Driven Design.**
> The spec says *what* is true; the domain model says *how* it holds together. S4D is the product of the two.

**The name is the equation.** `SDD·DDD` is an `S` and a `D` framing four `D`s → **S4D**. Read `4` as *for* and it also spells **"Spec-for-Domain."**

---

## What is S4D?

S4D is an **experimental DDD practitioner running on top of SDD** — a workbench for practicing Domain-Driven Design with the discipline of a Spec-Driven Development workflow underneath it.

Instead of treating specs as throwaway prose and the domain model as tribal knowledge, S4D makes both **first-class, versioned artifacts** that co-evolve: every change starts as a spec, flows through an explicit workflow, and lands as domain code you can trace back to its intent.

## How it works

- **SDD layer — OpenSpec.** Change work is driven by [OpenSpec](https://github.com/JiangWay/openspec-schemas)'s spec-driven workflow. Each change moves through a defined chain of artifacts (proposal → design → specs → tasks → …) before a line of code is written.
- **DDD layer — NestJS reference implementation.** The domain is modeled and implemented in **NestJS**, the starting-point reference stack for turning specs into bounded contexts, aggregates, and application services.
- **Extensible via schemas.** The workflow itself is pluggable. A **schema** defines which artifacts exist and how they chain together — swap it to reshape the process without touching the code. This repo currently runs the [`superpowers-bridge`](openspec/schemas/superpowers-bridge/) schema (OpenSpec × Superpowers), and OpenSpec's built-in `spec-driven` schema is always available as a fallback.

## Current schema

The active workflow is **`superpowers-bridge`**, whose artifact chain is:

```
brainstorm → proposal → design → specs → tasks → plan → verify → retrospective
```

The apply phase uses git worktrees + subagent-driven development, bringing TDD and code review transitively.

```bash
openspec schemas                              # list available schemas
openspec schema which superpowers-bridge      # show where the active schema resolves from
```

Drive change work with the `/opsx:*` commands — `/opsx:propose` (one-shot: create a change and generate all planning artifacts), then `/opsx:apply`, `/opsx:update`, `/opsx:sync`, `/opsx:archive`.

## Layout

```
openspec/
  config.yaml                 # selects the active schema
  schemas/superpowers-bridge/ # project-local workflow schema
  specs/                      # main specifications
  changes/                    # in-flight change proposals
CLAUDE.md                     # workflow-routing guidance for AI agents
```

## The `s4d` plugin

This repo also ships **`s4d`**, a Claude Code plugin (`.claude-plugin/plugin.json`) that
brings the DDD layer to *any* OpenSpec project — not just this one. Rather than defining
its own rigid schema, it **forks the adopter's chosen base schema** and bakes a DDD layer
into the fork:

- DDD-flavored sections injected into the `design`/`spec` templates (Ubiquitous Language,
  Bounded Contexts, Aggregates, Entities & Value Objects, Domain Events, Repositories).
- Rule-injection snippets added to the `design`/`specs`/`apply`/`verify` instructions.
- Copied rule packs under the forked schema's `rules/`: a mandatory **`core`** pack
  (`CORE-1`…`CORE-8` — entity identity, value-object immutability, aggregate boundaries,
  repositories, domain events, framework-free domain layer, ubiquitous language) plus
  opt-in **framework packs** (currently `nestjs`, `NEST-1`…`NEST-6`) selected from
  `assets/registry.yaml`.

All of this is delivered through one skill:

### Running the skill

In a Claude Code session inside an OpenSpec project, invoke:

```
s4d:adopt-openspec
```

(or trigger phrases like *"adopt s4d"*, *"add DDD to openspec"*, *"set up DDD schema"*).
The skill (`skills/adopt-openspec/SKILL.md`) will:

1. Ask which existing OpenSpec schema to fork as the base, and which framework packs to
   apply (`core` is always included).
2. Fork that schema (`openspec schema fork <base> <name>`) — skipped on re-runs so
   already-injected content is never wiped.
3. Inject the DDD template/instruction fragments into the fork's `design`/`specs`/`apply`/
   `verify` artifacts, wherever they exist (marker-region based, so re-running only
   refreshes s4d-managed content).
4. Validate the plugin's own rule library (`assets/validate_rules.py`) before copying the
   `core` + selected framework rule packs into the fork's `rules/`.
5. Point `openspec/config.yaml` at the new forked schema and run
   `openspec schema validate <name>`, reporting the result — validation is **advisory**:
   failures are surfaced to the adopter rather than silently reverted.

It is safe to re-run at any time (e.g. to add a newly selected framework pack, or to
refresh after this plugin's own rule packs change).

## Status

**Experimental.** S4D is an early scaffold: the SDD workflow is wired up and the NestJS reference implementation is the next frontier. Expect the process, the schema, and the domain model to move.
