## 1. Move the glossary out of the design template

- [x] 1.1 Remove the `### Ubiquitous Language` section from
      `assets/templates/design.ddd.md` (keep Bounded Contexts, Aggregates,
      Entities/VOs, Domain Events, Services, Repositories)

## 2. Add the durable glossary to the spec template

- [x] 2.1 Add a `## Ubiquitous Language` section (term → definition placeholder)
      to `assets/templates/spec.ddd.md`, inside the `<!-- s4d:begin/end -->`
      markers, framed to sit beside `## Purpose`
- [x] 2.2 Keep the existing "names MUST match the Ubiquitous Language glossary"
      guidance, now pointing at that section

## 3. Anchor LANG-1

- [x] 3.1 Reword `LANG-1` in `assets/rules/core/design.md` to name the capability
      spec's `## Ubiquitous Language` section as the SSoT
      (identifiers match the UL "as recorded in that context's `## Ubiquitous
      Language` spec section")

## 4. Docs

- [x] 4.1 Update `CLAUDE.md` and `skills/adopt-openspec/SKILL.md` (and any
      instruction snippet) that reference where the glossary lives
- [x] 4.2 Add a "Future enhancements" note to `README.md` recording
      **bounded-context-as-a-spec-grouping** (a first-class context grouping over
      capabilities, so a shared glossary need not be duplicated per capability)

## 5. Verify

- [x] 5.1 `python3 assets/validate_rules.py` prints `ok`
- [x] 5.2 `openspec validate --all` passes — confirm a top-level
      `## Ubiquitous Language` spec section is tolerated (analogous to `## Purpose`)
- [x] 5.3 Confirm the glossary appears in the `spec` fragment and no longer in the
      `design` fragment
