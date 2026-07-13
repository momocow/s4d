## Why

Today only the `apply` step references `rules/`, so the **design phase never
consults the DDD rule packs** — even though the core pack is overwhelmingly
*design-time modeling* rules (aggregate boundaries, entity/VO classification,
event modeling, context map, ubiquitous language). Modeling guidance is therefore
"enforced" (advisorily) only after code exists. The design template restates those
rules as prose — a hand-maintained shadow that already drifted (phantom `CORE-*`
ids). Handling this now, while the skill is being assessed for a deterministic
CLI, keeps the rule library and the phases that consume it coherent, shrinks the
drift class, and gives the four injection sites an explicit contract instead of
silent skips.

## What Changes

**Core rule-pack layout**
- From: `assets/rules/core/` is a flat set of concept-grouped `.md` files
  (`design.md`, `model.md`, `aggregates.md`, `lifecycle.md`).
- To: phase-first subfolders — `rules/core/modeling/` (read at design + apply +
  verify) and `rules/core/implementation/` (apply + verify only). Rule **content
  is unchanged**; relocation only.
- Reason: let the design phase load a minimal, framework-agnostic modeling context.
- Impact: non-breaking (the skill copies the `core` directory recursively).

**Per-phase rule referencing**
- From: only the `apply` instruction points at `rules/`.
- To: `design` references `rules/core/modeling/`; `apply`/`verify` reference
  modeling + implementation + framework packs.
- Reason: fixes "design never consults rules"; frameworks/impl-mechanics enter at
  implementation, not design.

**Rule discovery / validation**
- From: `validate_rules.py` discovers core files non-recursively (`glob("*.md")`).
- To: recursive discovery, so nested phase folders are found; framework packs stay
  flat and keep working.

**Injection-site combination handling**
- From: the skill silently "skips + reports" any absent site.
- To: a two-tier contract — hard-error the combinations it *cannot* execute; warn +
  explain the ones that run but yield degenerate DDD. When a warn is caused by a
  *missing artifact*, the skill additionally offers an **opt-in remediation**: on
  explicit request (`--fix`/confirm) it scaffolds the missing artifact so the DDD
  layer has a home. Never automatic.

**Rule severity + enforcing verify**
- From: every rule is verified advisorily; verify never blocks.
- To: each rule declares a required `Severity: error | warn | info`. Verify becomes
  **severity-gated** — a detected `error`-severity violation blocks verify;
  `warn`/`info` stay advisory. `validate_rules.py` validates that every rule
  declares a valid severity.
- Reason: the adopter wants verify to actually enforce hard invariants, while
  heuristic checks stay non-blocking.

**Verify conformance rule ids**
- From: `ddd-conformance-verify` references non-existent `CORE-7` / `CORE-2` and a
  `CORE-*`/`NEST-*` id scheme.
- To: real ids — infra-import → `DEP-1`, VO setter → `VO-2`; bare core ids +
  `NEST:*` pack ids.

## Capabilities

### New Capabilities
<!-- none — this change modifies existing capabilities -->

### Modified Capabilities
- `ddd-rule-packs`: core pack stored as phase-first subfolders; each rule declares a
  required `Severity`; baked-in delivery references rules per-phase; ids + severities
  validated across the directory recursively.
- `adoption-skill`: injection-site combination contract (two-tier hard-error /
  warn-and-explain, plus opt-in remediation that scaffolds a missing artifact)
  replaces silent skip-and-report; the `design` instruction now references the
  modeling rule subset.
- `ddd-conformance-verify`: conformance layer is **severity-gated enforcement**
  (`error` blocks, `warn`/`info` advisory) instead of purely advisory; checklist +
  automated checks reference the real rule-id scheme (`DEP-1`, `VO-2`, bare core +
  `NEST:*`) and span modeling + implementation + selected packs.

## Impact

- **Assets:** `assets/rules/core/**` (restructured into `modeling/` +
  `implementation/`, each rule gains a `Severity`), `assets/validate_rules.py`
  (recursive discovery + severity validation),
  `assets/instructions/{design,apply,verify}.snippet.md`.
- **Skill & docs:** `skills/adopt-openspec/SKILL.md` (asset list + Step 6
  combination report + opt-in remediation), `CLAUDE.md` (rule-pack layout, rule
  format with `Severity`, "how to add a pack").
- **Coupling:** rewrites the `apply`/`verify` snippets already corrected by the
  direct commit `🐛 Fix phantom rule ids/paths…` (branch `fix-ddd-snippet-id-drift`).
- **No migration:** the plugin is unpublished with no existing adopter forks, so
  there is no flat→nested rule migration; a plain overwrite copy suffices. No
  deployment/API/DB impact — plugin asset reorg only.
