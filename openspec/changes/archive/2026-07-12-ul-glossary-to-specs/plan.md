# UL Glossary → Specs Layer — Implementation Plan

> **For agentic workers:** implement task-by-task. Authored directly (not via an
> interactive writing-plans session) to keep the `/opsx:propose` one-shot flow
> moving; follows writing-plans principles — micro-steps, exact paths, a
> verification gate, commit point.

**Goal:** Relocate the Ubiquitous Language glossary from the transient design
template to a durable `## Ubiquitous Language` section of the capability spec,
and anchor `LANG-1` there.

**Architecture:** The glossary becomes a durable, edited-in-place spec section
(like `## Purpose`); the design template keeps only the modeling reasoning.

**Verification gate:** `validate_rules.py` → `ok`; `openspec validate --all`
passes with the new spec section.

---

## Task 1: Design template — drop the glossary

- [ ] **Step 1:** In `assets/templates/design.ddd.md`, delete the
      `### Ubiquitous Language` heading and its `<!-- glossary: … -->` comment.
      Leave Bounded Contexts, Aggregates, Entities/VOs, Domain Events, Services,
      Repositories intact within the `<!-- s4d:begin/end -->` region.

## Task 2: Spec template — add the durable glossary

- [ ] **Step 1:** In `assets/templates/spec.ddd.md`, add within the marker region
      a `## Ubiquitous Language` section with a `<!-- term → definition -->`
      placeholder and a one-line note that it sits beside `## Purpose` and is the
      SSoT for names.
- [ ] **Step 2:** Keep the "names MUST match the Ubiquitous Language glossary"
      bullet; reword it to reference that section.

## Task 3: Anchor LANG-1

- [ ] **Step 1:** In `assets/rules/core/design.md`, reword `LANG-1`'s Rule to:
      "Code identifiers MUST match the Ubiquitous Language of their bounded
      context, as recorded in that context's `## Ubiquitous Language` spec
      section." Keep `Refines: none` and the Source; the Check may reference the
      spec glossary as the comparison set.

## Task 4: Docs

- [ ] **Step 1:** Update `CLAUDE.md` and `skills/adopt-openspec/SKILL.md` where
      they describe the glossary's location (design → spec).
- [ ] **Step 2:** Add a `## Future enhancements` note to `README.md`:
      **bounded-context-as-a-spec-grouping** — a first-class context grouping over
      OpenSpec capabilities so a shared Ubiquitous Language need not be repeated
      per capability spec.

## Task 5: Verify & commit

- [ ] **Step 1:** `python3 assets/validate_rules.py` → `ok`.
- [ ] **Step 2:** `openspec validate --all` → passes; specifically confirm a
      top-level `## Ubiquitous Language` section validates (analogous to
      `## Purpose`). If it doesn't, nest it under an accepted section and note it.
- [ ] **Step 3:** `grep -n 'Ubiquitous Language' assets/templates/*.md` → present
      in `spec.ddd.md`, absent in `design.ddd.md`.
- [ ] **Step 4:** commit (gitmoji `♻️`).
