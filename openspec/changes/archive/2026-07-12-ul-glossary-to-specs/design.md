## Context

The Ubiquitous Language glossary is injected into the s4d **design** template
(`design.ddd.md` → `### Ubiquitous Language`). `design.md` is change-scoped —
archived on completion, never synced — so the glossary is fragmented,
archive-dependent, and not queryable. `LANG-1` was left unanchored for lack of a
durable SSoT. This change relocates the glossary to a durable section of the
capability spec and anchors `LANG-1` there.

## Goals / Non-Goals

**Goals:** a durable, per-context `## Ubiquitous Language` section in
`specs/<cap>/spec.md` (beside `## Purpose`); design template keeps modeling
reasoning minus the glossary; `LANG-1` anchored at the spec glossary.

**Non-Goals:** no new OpenSpec sync machinery (glossary is edited in place like
`Purpose`); no bounded-context grouping construct (noted as future); no change to
the rule *set* beyond `LANG-1`'s wording.

## Decisions

### D1: Glossary as a `## Ubiquitous Language` section in the capability spec
- **Choice:** inject a `## Ubiquitous Language` section (term → definition) into
  the spec template so it lands in `specs/<cap>/spec.md` beside `## Purpose`.
- **Rationale:** `Purpose` proves specs already carry durable, non-Requirement
  prose edited in place; the glossary is the same shape. Most "specs-like",
  which is what was asked for.
- **Alternatives:** dedicated `glossary.md` per context (extra artifact
  convention); terms-as-Requirements (forces prose into Requirement/Scenario
  shape). Both rejected.

### D2: One glossary section per capability spec, scoped to its context
- **Choice:** each capability spec carries its own glossary section; where
  capabilities share a context, the language is repeated per spec.
- **Rationale:** OpenSpec `specs/` is a flat capability list with no
  bounded-context grouping; per-capability is the simplest durable home.
- **Alternative:** a "context-root" capability holding the shared glossary —
  rejected (needs a grouping OpenSpec doesn't model). Noted as a future
  enhancement.

### D3: Move the glossary from the design template to the spec template
- **Choice:** remove `### Ubiquitous Language` from `design.ddd.md`; add a
  `## Ubiquitous Language` section to `spec.ddd.md`. Design keeps Bounded
  Contexts, Aggregates, Entities/VOs, Events, Services, Repositories.
- **Rationale:** design owns the modeling *reasoning* (transient, archived); the
  glossary is durable domain knowledge and belongs with the spec.

### D4: Anchor `LANG-1` at the spec glossary
- **Choice:** reword `LANG-1` to: *"Code identifiers MUST match the Ubiquitous
  Language of their bounded context, as recorded in that context's `##
  Ubiquitous Language` spec section."*
- **Rationale:** gives the rule a real SSoT; closes the deferred item.

### D5: Edited in place, not sync-managed
- **Choice:** the glossary section is maintained directly in the durable spec.
- **Rationale:** OpenSpec's delta sync moves only Requirements; `Purpose` is
  already an unsynced durable section, and the glossary follows that precedent.

## Risks / Trade-offs

- [Risk] `openspec validate` might reject an extra top-level `## Ubiquitous
  Language` section → Mitigation: `## Purpose` is already a non-Requirements
  section that validates; verify with `openspec validate --all` during apply, and
  fall back to nesting under an existing section if needed.
- [Trade-off] Glossary duplicated across capabilities that share a context (D2)
  → accepted until a context-grouping construct exists.
- [Trade-off] Not carried by `/opsx:sync` (D5) → accepted; matches `Purpose`.

## Migration Plan

Plugin-asset change, no runtime surface. 1) Edit `design.ddd.md` (drop glossary)
and `spec.ddd.md` (add `## Ubiquitous Language`). 2) Reword `LANG-1`. 3) Update
`SKILL.md`/snippets/`CLAUDE.md` references. 4) `validate_rules.py` → `ok`;
`openspec validate --all` passes. Rollback: revert the commit. Existing adopters
re-run `s4d:adopt-openspec` to pick up the moved section (idempotent, marker-
scoped); glossary content already authored in their `design.md` is copied over
by hand on first migration.

## Open Questions

- Confirm `openspec validate` tolerates the new top-level spec section (expected
  yes, by analogy to `## Purpose`; verified during apply).
