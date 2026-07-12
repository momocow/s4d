## Why

The s4d plugin captures the Ubiquitous Language glossary in the **design**
template, but `design.md` is change-scoped: it is archived and never synced to a
durable location, so the glossary is fragmented per change, archive-commit-
dependent, and not queryable as current truth. Rule `LANG-1` ("identifiers match
the Ubiquitous Language") consequently has no durable SSoT and is unanchored.
Moving the glossary into a `## Ubiquitous Language` section of the capability
spec — beside the existing durable `## Purpose` — gives it a stable, per-context
home and lets `LANG-1` point at real ground truth.

## What Changes

**Glossary home**
- From: `### Ubiquitous Language` (glossary) lives in the `design` template
  fragment (`design.ddd.md`) → ends up in the transient, archived `design.md`.
- To: a durable `## Ubiquitous Language` section injected by the `spec` template
  fragment (`spec.ddd.md`) → lands in the adopter's `specs/<cap>/spec.md`, beside
  `## Purpose`, edited in place.
- Reason: durable, per-context, queryable SSoT.

**Design template**
- From: design fragment lists Ubiquitous Language among its DDD sections.
- To: design fragment drops the glossary (keeps Bounded Contexts, Aggregates,
  Entities/VOs, Events, Services, Repositories — the modeling *reasoning*).

**Rule anchor**
- From: `LANG-1` names no SSoT.
- To: `LANG-1` names the capability spec's `## Ubiquitous Language` section as the
  glossary code identifiers are matched against.

## Capabilities

### New Capabilities
<!-- none -->

### Modified Capabilities
- `ddd-artifact-templates`: the Ubiquitous Language glossary moves from the
  `design` template fragment to a durable `## Ubiquitous Language` section
  injected by the `spec` template fragment; a new requirement records the
  glossary as the durable, per-context SSoT.

<!--
ddd-rule-packs is NOT a modified capability at the spec level: its "Core rule
pack" requirement already covers "ubiquitous language (LANG)" generically; the
LANG-1 SSoT-anchor reword is rule-content implementation (see Impact).
-->

## Impact

- Files: `assets/templates/design.ddd.md` (drop glossary),
  `assets/templates/spec.ddd.md` (add durable `## Ubiquitous Language` section),
  `assets/rules/core/design.md` (`LANG-1` reword to anchor the SSoT),
  `skills/adopt-openspec/SKILL.md` / instruction snippets if they reference the
  glossary's location, `CLAUDE.md` docs.
- Sync caveat: like `## Purpose`, the glossary section is edited in place and is
  not carried by OpenSpec's requirement-delta sync.
- Verification: `python3 assets/validate_rules.py` prints `ok`;
  `openspec validate --all` passes.
