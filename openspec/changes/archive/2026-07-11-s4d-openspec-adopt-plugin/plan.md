# s4d DDD Plugin Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Turn this repo into a Claude Code plugin whose `adopt-openspec` skill forks a chosen OpenSpec base schema and bakes in a DDD layer (templates + rule packs + advisory verify), driven by a DDD asset library.

**Architecture:** A Claude Code plugin ships (1) a DDD asset library under `assets/` (registry, template fragments, rule packs, instruction snippets) and (2) a procedural `SKILL.md` that forks a base schema with `openspec schema fork`, then injects the assets into the fork via idempotent `<!-- s4d:begin -->…<!-- s4d:end -->` marker regions and baked-in `rules/` copies. Runtime is pure OpenSpec.

**Tech Stack:** Markdown (SKILL.md, rule packs, templates), YAML (registry, plugin/openspec config), OpenSpec CLI (`schema fork|validate`, `schemas`), Claude Code plugin system. No application runtime — "tests" are validation commands (YAML parse, `openspec schema validate`, grep assertions on fixtures).

## Global Constraints

- Marker format is exactly `<!-- s4d:begin -->` … `<!-- s4d:end -->` (single region per managed block); re-injection replaces in place, never duplicates.
- Rule ids: `CORE-<n>` in `assets/rules/core.md`; `NEST-<n>` in `assets/rules/frameworks/nestjs.md`. A REFINE entry names an existing rule id and has its own id.
- `core` pack is always active; framework packs are opt-in via `assets/registry.yaml`.
- Assets are resolved at runtime via `${CLAUDE_PLUGIN_ROOT}/assets/...`.
- Adopter rule packs are baked in (copied) to `schemas/<name>/rules/`; default schema name is `s4d`.
- Verify conformance is advisory (never blocks the overall decision).
- Commit style: gitmoji (emoji-prefixed subject, no `feat:`/`fix:` prefix) per repo CLAUDE.md.
- Confirm `.claude-plugin/plugin.json` fields against current Claude Code docs before authoring (do not assume).

---

## Task 1: Plugin manifest & layout scaffold

**Files:**
- Create: `.claude-plugin/plugin.json`
- Create: `skills/adopt-openspec/` (dir), `assets/templates/` (dir), `assets/rules/frameworks/` (dir), `assets/instructions/` (dir)
- Reference: current Claude Code plugin docs

**Interfaces:**
- Produces: a loadable plugin manifest; directory skeleton every later task writes into.

- [ ] **Step 1: Confirm plugin.json schema (already verified — see below)**

Confirmed against the official Claude Code plugin docs (code.claude.com/docs/en/plugins-reference):
- **`name` is the ONLY required field**; it must be a unique **kebab-case** identifier and is used to **namespace the plugin's components** (skills/agents are surfaced as `<plugin-name>:<component>`).
- Recommended: `version`, `description`, `author` (`{name,email,url}`). Optional: `displayName`, `homepage`, `repository`, `license`, `keywords`, and custom component paths (`skills`, `commands`, `agents`, `hooks`, `mcpServers`, …), `dependencies`.
- **Plugin name decision:** `s4d` — valid single-segment kebab-case. Because it namespaces components, the skill is named `adopt-openspec` (surfaces as `s4d:adopt-openspec`), avoiding a doubled `s4d`.
(Re-fetch only if authoring reveals a field mismatch.)

- [ ] **Step 2: Write the manifest**

Create `.claude-plugin/plugin.json` with the confirmed fields, e.g.:
```json
{
  "name": "s4d",
  "version": "0.1.0",
  "description": "Bring Domain-Driven Design into OpenSpec projects: fork a base schema and bake in DDD templates + rule packs.",
  "author": { "name": "MomoCow" }
}
```
(Adjust keys to match Step 1 findings.)

- [ ] **Step 3: Create the directory skeleton**

```bash
mkdir -p skills/adopt-openspec assets/templates assets/rules/frameworks assets/instructions
```

- [ ] **Step 4: Verify manifest parses**

Run: `python3 -c "import json;json.load(open('.claude-plugin/plugin.json'));print('ok')"`
Expected: `ok`

- [ ] **Step 5: Commit**

```bash
git add .claude-plugin assets skills
git commit -m "🎉 Scaffold s4d Claude Code plugin layout"
```

---

## Task 2: Core rule pack (CORE-1..CORE-8)

**Files:**
- Create: `assets/rules/core.md`

**Interfaces:**
- Produces: `CORE-1`..`CORE-8` rule ids referenced by the nestjs pack, verify snippet, and validator.

- [ ] **Step 1: Write the rule-entry format doc block**

At the top of `assets/rules/core.md`, define the entry shape so packs are machine-scannable:
```markdown
<!-- Rule entry format:
### CORE-<n>: <title>
- **Rule:** <normative statement using SHALL/MUST>
- **Refines:** <rule-id | none>
- **Check:** <optional cheap automated signal>
-->
```

- [ ] **Step 2: Author CORE-1..CORE-8**

Write each rule with a stable id (framework-agnostic):
```markdown
### CORE-1: Entity identity equality
- **Rule:** Entities MUST be considered equal by identity (id), never by reference or attribute values.
- **Refines:** none

### CORE-2: Value objects are immutable and id-less
- **Rule:** Value objects MUST have no identity, MUST be immutable, MUST validate on construction, and MUST compare by structural value.
- **Refines:** none
- **Check:** value-object class exposing a setter → warn

### CORE-3: Aggregate root is the sole entry point
- **Rule:** External code MUST reference an aggregate only via its root; internal entities MUST NOT be referenced from outside the boundary.
- **Refines:** none

### CORE-4: Invariants inside the boundary; one aggregate per transaction
- **Rule:** Invariants MUST be enforced inside the aggregate; a single transaction MUST modify at most one aggregate instance.
- **Refines:** none

### CORE-5: One repository per aggregate root
- **Rule:** Each aggregate root SHALL have one repository that returns fully hydrated aggregates; partial loads MUST NOT leak.
- **Refines:** none

### CORE-6: Domain events are past-tense, dispatched post-persistence
- **Rule:** Domain events MUST be named in past tense and dispatched only after the aggregate is persisted.
- **Refines:** none

### CORE-7: Domain layer free of framework/infra deps
- **Rule:** The domain layer MUST NOT import framework or infrastructure packages (dependency inversion).
- **Refines:** none
- **Check:** domain-layer file importing a framework/infra package → warn

### CORE-8: Ubiquitous language in code
- **Rule:** Code identifiers MUST match the design's Ubiquitous Language glossary.
- **Refines:** none
```

- [ ] **Step 3: Verify ids are unique and well-formed**

Run: `grep -oE '^### CORE-[0-9]+' assets/rules/core.md | sort | uniq -d`
Expected: empty output (no duplicates)

- [ ] **Step 4: Commit**

```bash
git add assets/rules/core.md
git commit -m "✨ Add framework-agnostic DDD core rule pack (CORE-1..8)"
```

---

## Task 3: NestJS rule pack (NEST-*) + registry

**Files:**
- Create: `assets/rules/frameworks/nestjs.md`
- Create: `assets/registry.yaml`

**Interfaces:**
- Consumes: `CORE-1`..`CORE-8` (as REFINE targets).
- Produces: pack id `nestjs` (language `typescript`); registry entries the skill reads.

- [ ] **Step 1: Author nestjs pack with ADD + REFINE**

```markdown
### NEST-1: Explicit entity equality
- **Rule:** Entities MUST implement an explicit `equals(other)`; identity MUST NOT rely on the ORM identity map.
- **Refines:** CORE-1

### NEST-2: Keep framework decorators off domain classes
- **Rule:** Domain model classes MUST NOT carry NestJS/ORM decorators; persistence mapping lives in infrastructure.
- **Refines:** CORE-7

### NEST-3: Repository port + adapter
- **Rule:** Repositories SHALL be defined as domain-layer interfaces (ports) and implemented as `@Injectable()` adapters; ORM repository types MUST NOT appear in the domain.
- **Refines:** CORE-5

### NEST-4: Value objects as embedded/serialized columns
- **Rule:** Value objects SHOULD be persisted as embedded or serialized columns and MUST remain immutable (readonly, no setters).
- **Refines:** CORE-2

### NEST-5: Provider tokens for ports
- **Rule:** Repository/service ports MUST be wired via injection tokens, not concrete classes.
- **Refines:** none

### NEST-6: Domain events via post-commit dispatch
- **Rule:** Domain events SHALL be dispatched after the transaction commits (event emitter or outbox), never mid-transaction.
- **Refines:** CORE-6
```

- [ ] **Step 2: Author the registry**

```yaml
# assets/registry.yaml — framework pack registry. Adding a pack = new file + entry here.
packs:
  - id: nestjs
    label: "NestJS (TypeScript)"
    language: typescript
    requires: []
    file: rules/frameworks/nestjs.md
```

- [ ] **Step 3: Verify registry parses and file exists**

Run: `python3 -c "import yaml;d=yaml.safe_load(open('assets/registry.yaml'));import os;[os.stat('assets/'+p['file']) for p in d['packs']];print('ok')"`
Expected: `ok`

- [ ] **Step 4: Commit**

```bash
git add assets/rules/frameworks/nestjs.md assets/registry.yaml
git commit -m "✨ Add NestJS DDD rule pack and framework registry"
```

---

## Task 4: Rule-pack validator

**Files:**
- Create: `assets/validate_rules.py`

**Interfaces:**
- Consumes: `assets/rules/core.md`, `assets/rules/frameworks/*.md`, `assets/registry.yaml`.
- Produces: exit code 0 (valid) / non-zero (violations) — used by fixture tests and by the skill before injection.

- [ ] **Step 1: Write the failing test invocation**

Run: `python3 assets/validate_rules.py`
Expected: FAIL — "No such file" (script not created yet)

- [ ] **Step 2: Implement the validator**

Create `assets/validate_rules.py` that:
1. Parses all `### <ID>:` headers from `core.md` and each registry pack file.
2. Asserts ids are unique across all packs.
3. Asserts every `- **Refines:** <id>` (other than `none`) resolves to a known id.
4. Asserts every registry `file` exists and every pack `id` matches the ids used in its file's namespace prefix.
Print `ok` and exit 0 when clean; print each violation and exit 1 otherwise.

- [ ] **Step 3: Run against current assets**

Run: `python3 assets/validate_rules.py`
Expected: `ok` (exit 0)

- [ ] **Step 4: Negative test**

Temporarily add `- **Refines:** CORE-99` to a nestjs entry, run the validator.
Expected: non-zero exit citing the dangling refine. Revert the edit.

- [ ] **Step 5: Commit**

```bash
git add assets/validate_rules.py
git commit -m "✅ Add rule-pack id/refine validator"
```

---

## Task 5: DDD template fragments

**Files:**
- Create: `assets/templates/design.ddd.md`
- Create: `assets/templates/spec.ddd.md`

**Interfaces:**
- Produces: marker-wrapped fragments the skill injects into a forked base's `design`/`spec` templates.

- [ ] **Step 1: Author design fragment**

Wrap the whole fragment in markers:
```markdown
<!-- s4d:begin -->
## Domain Model (DDD)

### Ubiquitous Language
<!-- glossary: term → definition -->

### Bounded Contexts & Context Map
<!-- contexts + relationships: partnership / customer-supplier / conformist / ACL / shared kernel -->

### Aggregates
<!-- per aggregate: root, entities, invariants, transaction boundary -->

### Entities & Value Objects
<!-- entities (identity) vs value objects (immutable, structural equality) -->

### Domain Events
<!-- past-tense events, when raised, who consumes -->

### Domain vs Application Services
### Repositories (one per aggregate root)
<!-- s4d:end -->
```

- [ ] **Step 2: Author spec fragment**

```markdown
<!-- s4d:begin -->
### DDD spec guidance
- Frame requirements as aggregate behaviors and invariants.
- Write scenarios as `WHEN <command> THEN <event/state>` using level-4 `#### Scenario:` headers (OpenSpec requires level-4).
- Names MUST match the Ubiquitous Language glossary.
<!-- s4d:end -->
```

- [ ] **Step 3: Verify markers are balanced**

Run: `for f in assets/templates/*.ddd.md; do echo "$f $(grep -c s4d:begin $f) $(grep -c s4d:end $f)"; done`
Expected: each file shows `1 1`

- [ ] **Step 4: Commit**

```bash
git add assets/templates
git commit -m "✨ Add DDD design and spec template fragments"
```

---

## Task 6: Instruction snippets

**Files:**
- Create: `assets/instructions/design.snippet.md`, `assets/instructions/specs.snippet.md`, `assets/instructions/apply.snippet.md`, `assets/instructions/verify.snippet.md`

**Interfaces:**
- Consumes: rule ids (CORE-*/NEST-*) for the verify snippet.
- Produces: marker-wrapped instruction text the skill injects into the fork's artifact instructions.

- [ ] **Step 1: Author design & specs snippets**

Each wrapped in `s4d:begin/end`, instructing authors to complete the injected DDD template sections and keep names aligned to the glossary.

- [ ] **Step 2: Author apply snippet**

```markdown
<!-- s4d:begin -->
Before implementing, read the DDD rule packs in `schemas/<name>/rules/`:
always apply `core.md` (CORE-*); apply each copied `frameworks/*.md` pack.
When a framework rule REFINES a core rule, the refinement takes precedence.
<!-- s4d:end -->
```

- [ ] **Step 3: Author verify snippet (advisory)**

```markdown
<!-- s4d:begin -->
### DDD conformance (advisory — does NOT block)
- Render every active rule id (core + selected packs) as a reviewer checklist.
- Cheap warnings: domain-layer file importing a framework/infra package → CORE-7;
  value-object class exposing a setter → CORE-2.
- These are warnings only; the overall verify decision is unaffected.
<!-- s4d:end -->
```

- [ ] **Step 4: Verify markers balanced**

Run: `for f in assets/instructions/*.snippet.md; do echo "$f $(grep -c s4d:begin $f) $(grep -c s4d:end $f)"; done`
Expected: each `1 1`

- [ ] **Step 5: Commit**

```bash
git add assets/instructions
git commit -m "✨ Add DDD instruction snippets (design/specs/apply/verify)"
```

---

## Task 7: adopt-openspec skill

**Files:**
- Create: `skills/adopt-openspec/SKILL.md`

**Interfaces:**
- Consumes: `${CLAUDE_PLUGIN_ROOT}/assets/*`, `openspec schemas|schema fork|schema validate`.
- Produces: a forked, DDD-injected schema in the adopter repo + activated `config.yaml`.

- [ ] **Step 1: Write frontmatter + overview**

```markdown
---
name: adopt-openspec
description: Use when adopting DDD into an OpenSpec project — forks a chosen base schema and bakes in DDD templates + rule packs. Triggers on "adopt s4d", "add DDD to openspec", "set up DDD schema".
---
```

- [ ] **Step 2: Document the inputs step**

Instruct: run `openspec schemas` → prompt base; read `${CLAUDE_PLUGIN_ROOT}/assets/registry.yaml` → prompt framework packs (multi-select, `core` always on); prompt schema name (default `s4d`).

- [ ] **Step 3: Document the fork step**

`openspec schema fork <base> <name>`; then read the forked `openspec/schemas/<name>/schema.yaml` and build a map of artifact id → template path + instruction location. Do not assume fixed paths.

- [ ] **Step 4: Document marker-region injection helper**

Define the idempotent rule: for a target file + fragment, if an `s4d:begin/end` region exists, replace its contents in place; else append the fragment. Apply to design/spec templates and design/specs/apply/verify instructions. Skip + report any artifact the base lacks.

- [ ] **Step 5: Document baked-in rule copy**

Run `python3 ${CLAUDE_PLUGIN_ROOT}/assets/validate_rules.py` first; then copy `core.md` + each selected `frameworks/<id>.md` into `openspec/schemas/<name>/rules/`.

- [ ] **Step 6: Document activation + validation**

Set `openspec/config.yaml → schema: <name>`; run `openspec schema validate <name>`; report result and which snippets were applied/skipped.

- [ ] **Step 7: Verify SKILL.md frontmatter parses**

Run: `python3 -c "import re,sys;t=open('skills/adopt-openspec/SKILL.md').read();assert t.startswith('---') and 'name: adopt-openspec' in t;print('ok')"`
Expected: `ok`

- [ ] **Step 8: Commit**

```bash
git add skills/adopt-openspec/SKILL.md
git commit -m "✨ Add adopt-openspec skill"
```

---

## Task 8: Fold legacy stub & docs

**Files:**
- Delete: `src/schema.yaml`, `src/templates/design.md` (fold intent into assets)
- Modify: `README.md`, `CLAUDE.md`

- [ ] **Step 1: Confirm stub intent is represented in assets**

Diff `src/templates/design.md` against `assets/templates/design.ddd.md`; ensure nothing unique is lost.

- [ ] **Step 2: Remove the stray stub**

```bash
git rm -r src
```

- [ ] **Step 3: Document the plugin**

Update `README.md` (what the plugin is, how to run the skill) and `CLAUDE.md` (plugin overview + "how to add a new framework pack": drop `frameworks/<name>.md`, add a `registry.yaml` entry, ensure ids/refines validate).

- [ ] **Step 4: Verify no stray stub remains**

Run: `test ! -e src/schema.yaml && echo ok`
Expected: `ok`

- [ ] **Step 5: Commit**

```bash
git add -A
git commit -m "📝 Fold legacy stub into assets and document the plugin"
```

---

## Task 9: End-to-end fixture verification

**Files:**
- Create (temp, git-ignored): a throwaway adopter repo under the scratchpad

- [ ] **Step 1: Fixture — spec-driven, core only**

In a throwaway repo with OpenSpec initialized, run the skill selecting base `spec-driven`, no framework packs, name `s4d`.
Run: `openspec schema validate s4d`
Expected: valid; `openspec/schemas/s4d/rules/core.md` exists; design template contains one `s4d:begin` region.

- [ ] **Step 2: Fixture — superpowers-bridge + nestjs**

Fresh throwaway repo; run skill selecting base `superpowers-bridge`, pack `nestjs`, name `s4d`.
Run: `openspec schema validate s4d`
Expected: valid; `rules/nestjs.md` present; verify instruction contains the advisory conformance region; every NEST `Refines:` resolves to a real id (run `validate_rules.py` against the copied packs).

- [ ] **Step 3: Idempotency**

Re-run Step 2's adoption unchanged.
Run: `grep -rc 's4d:begin' openspec/schemas/s4d` and confirm no target file has >1 region; confirm files outside markers are byte-identical to the prior run (git diff shows no changes).
Expected: no duplicate regions, clean diff.

- [ ] **Step 4: Add-a-pack re-run**

(If a second pack exists) re-run selecting an additional pack; confirm it is copied + injected without disturbing prior content. If only `nestjs` exists, assert this path is documented as covered by the idempotency logic and note the single-pack limitation in the run log.

- [ ] **Step 5: Commit (fixtures are throwaway — nothing to commit)**

Record results in the change's verify.md when `/opsx:verify` runs. No repo commit for throwaway fixtures.
