<!--
Raw capture of superpowers:brainstorming output (decision log).
design.md reorganizes this into structured sections; do not duplicate.
-->

# Brainstorm — move the Ubiquitous Language glossary into the specs layer

## Background

The s4d plugin injects the Ubiquitous Language glossary into the **design**
template (`assets/templates/design.ddd.md` → `### Ubiquitous Language`). But
`design.md` is a change-scoped planning artifact: on archive it is `git mv`'d
into `openspec/changes/archive/<name>/` and is **never synced** to a durable
location (only requirement deltas sync). So the glossary is fragmented per
change, archive-commit-dependent, and not queryable as current truth. Rule
`LANG-1` ("identifiers match the Ubiquitous Language") therefore has no durable
SSoT to point at, and was left intentionally unanchored.

## Goal

Give the Ubiquitous Language a durable, per-context home in the committed specs
layer, and anchor `LANG-1` to it — so `design.md` keeps the modeling *reasoning*
while the glossary becomes durable domain knowledge.

## Key insight

`openspec/specs/<cap>/spec.md` already carries a durable prose section that is
**not** a Requirement: `## Purpose`. It is committed, edited in place, and
outlives any change. **A `## Ubiquitous Language` glossary is exactly analogous.**
So the glossary should live as a `## Ubiquitous Language` section in the
capability spec, beside `## Purpose`.

## Decision chain

**D1 — Glossary home: a `## Ubiquitous Language` section in the capability spec
(Option 1).** Sits beside `## Purpose`; most "specs-like"; per-context locality.
Rejected: a separate `glossary.md` artifact (extra convention), and
terms-as-Requirements (forces prose into Requirement/Scenario shape).

**D2 — One glossary section per capability spec, scoped to its context (choice
(i)).** OpenSpec `specs/` is a flat list of capabilities with no first-class
bounded-context grouping. Where several capabilities share a context, each
carries its own glossary section (minor duplication) rather than designating a
"context-root" spec. "Bounded-context-as-a-spec-grouping" is noted as a possible
future enhancement.

**D3 — Move the glossary from the design template to the spec template.**
`design.ddd.md` drops `### Ubiquitous Language` (design keeps the modeling
reasoning — Bounded Contexts, Aggregates, etc.); `spec.ddd.md` gains a durable
`## Ubiquitous Language` section so it lands in the adopter's
`specs/<cap>/spec.md`.

**D4 — Anchor `LANG-1` at the spec glossary.** Reword `LANG-1` (currently
unanchored) to name the capability spec's `## Ubiquitous Language` section as
the SSoT that code identifiers are checked against.

**D5 — Sync caveat: the glossary is edited in place, like `## Purpose`.**
OpenSpec's delta sync moves only Requirements, so the glossary section is not
carried by `/opsx:sync`; it is maintained directly in the durable spec. That is
acceptable and precedented (`Purpose` works the same way). "Durable" here means
"stable committed path, edited in place," not "flows through requirement sync."

## Trade-offs / notes

- **Duplication across capabilities sharing a context** (D2) — accepted; the
  alternative (context-root spec) needs a grouping OpenSpec doesn't model yet.
- **Not sync-managed** (D5) — accepted; matches `Purpose`. If future OpenSpec
  gains prose-section sync, the glossary rides it for free.
- **Scope:** capability `ddd-artifact-templates` (template moves) + a `LANG-1`
  rule-content reword in `ddd-rule-packs` (implementation of the anchor).
