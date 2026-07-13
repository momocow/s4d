---
name: adopt-openspec
description: Use when adopting DDD into an OpenSpec project — forks a chosen base schema and bakes in DDD templates + rule packs. Triggers on "adopt s4d", "add DDD to openspec", "set up DDD schema".
---

Bring Domain-Driven Design into an OpenSpec project by forking the adopter's
chosen workflow schema and baking a DDD layer into the fork: DDD-flavored
`design`/`spec` template sections, rule-injection snippets in the
`design`/`specs`/`apply`/`verify` instructions, and copied rule packs
(`core` + selected frameworks) under the forked schema's `rules/`.

Run this skill once to adopt. It is safe to re-run: re-running only refreshes
s4d-managed marker regions and rule-pack files, and adds any newly selected
framework packs — it never touches content outside markers or the adopter's
own change artifacts.

All source material this skill copies from lives in **this plugin**, resolved
via `${CLAUDE_PLUGIN_ROOT}`:

```
${CLAUDE_PLUGIN_ROOT}/assets/registry.yaml                      # framework pack registry
${CLAUDE_PLUGIN_ROOT}/assets/rules/core/modeling/*.md           # core modeling rules (design + apply + verify); concept-prefixed ids, always applied
${CLAUDE_PLUGIN_ROOT}/assets/rules/core/implementation/*.md     # core implementation rules (apply + verify only)
${CLAUDE_PLUGIN_ROOT}/assets/rules/<id>/*.md                    # opt-in per-framework pack (flat folder)
${CLAUDE_PLUGIN_ROOT}/assets/templates/design.ddd.md            # marker-wrapped design fragment
${CLAUDE_PLUGIN_ROOT}/assets/templates/spec.ddd.md               # marker-wrapped spec fragment
${CLAUDE_PLUGIN_ROOT}/assets/instructions/design.snippet.md      # marker-wrapped instruction snippet
${CLAUDE_PLUGIN_ROOT}/assets/instructions/specs.snippet.md       # "
${CLAUDE_PLUGIN_ROOT}/assets/instructions/apply.snippet.md       # "
${CLAUDE_PLUGIN_ROOT}/assets/instructions/verify.snippet.md      # "
${CLAUDE_PLUGIN_ROOT}/assets/validate_rules.py                   # pre-copy sanity check
```

Every one of these is consumed **by reference at run time** — read the
adopter's forked schema fresh each run, never assume the target repo already
looks a particular way.

## Step 1 — Gather inputs

1. **Base schema.** Run `openspec schemas --json` in the adopter repo. Present
   the list (name + description) and use the **AskUserQuestion tool** to let
   the adopter pick one as the fork source. If the project has only one schema,
   still confirm it rather than assuming.
2. **Framework packs.** Read `${CLAUDE_PLUGIN_ROOT}/assets/registry.yaml`. Its
   `packs:` list (currently just `nestjs`) is the full set of optional,
   selectable packs — present each pack's `label` and use the **AskUserQuestion
   tool** with multi-select enabled to let the adopter choose zero or more.
   Do **not** list `core` as a selectable option: `core` is mandatory and is
   always included regardless of what the adopter picks (per the "Defaults
   and core-always-on" requirement — selecting nothing still means "core
   only").
3. **Schema name.** Ask for the name of the forked schema, defaulting to
   `s4d` if the adopter accepts the default.

Record the three inputs (`base`, `packs` = `["core", ...selected]`, `name`)
before moving on — everything downstream is driven by them.

## Step 2 — Fork the base schema (idempotent)

Check whether `openspec/schemas/<name>/` already exists in the adopter repo.

- **If it does not exist yet** (first adoption run): run
  `openspec schema fork <base> <name>`.
- **If it already exists** (a re-run, e.g. re-selecting packs or refreshing
  after an upstream base update): **do not fork again** and never pass
  `--force`. Forking is a full overwrite of the destination — re-forking
  would silently wipe every rule pack and marker region this skill already
  injected. Skip straight to Step 3 against the existing forked schema.

Either way, `openspec/schemas/<name>/schema.yaml` must exist before continuing.
Note that `schema fork` does **not** touch `openspec/config.yaml` — activation
is a separate, explicit step (Step 6).

## Step 3 — Map artifacts by id (do not assume fixed paths)

Read `openspec/schemas/<name>/schema.yaml` (fresh, every run — a fork of a
different base, or a base that changes upstream, can have a different shape).
Different schemas name their template files differently and may omit
artifacts entirely (e.g. OpenSpec's built-in `spec-driven` schema has no
`verify` artifact at all), so **locate everything by id, never by a
hardcoded filename**.

For each of these four ids, determine whether it exists and, if so, where its
template and instruction text live:

| id | look for | template location | instruction location |
|---|---|---|---|
| `design` | an entry in `artifacts:` with `id: design` | that entry's `template:` value, resolved as `openspec/schemas/<name>/templates/<value>` | that entry's `instruction:` field (inline YAML string in `schema.yaml`) |
| `specs` | an entry in `artifacts:` with `id: specs` | that entry's `template:` value (commonly `spec.md`, singular — do not assume it matches the artifact id) | that entry's `instruction:` field |
| `apply` | the top-level `apply:` key | n/a (apply has no template) | `apply:`'s own `instruction:` field |
| `verify` | an entry in `artifacts:` with `id: verify` | not used by this skill | that entry's `instruction:` field |

If an id is not found (no matching `artifacts[].id`, or no top-level `apply:`
key), record it as **skipped** — this is expected and not an error. Continue
processing the remaining ids.

## Step 4 — Marker-region injection (idempotent helper)

This is the one rule applied six times (Step 4a/4b below). Learn it once:

> For a **target location** (a file, or a bounded span of text inside a file)
> and a **fragment** (one of this plugin's already marker-wrapped assets,
> each starting with `<!-- s4d:begin -->` and ending with `<!-- s4d:end -->`):
>
> 1. Search the target location for an existing `<!-- s4d:begin -->` ...
>    `<!-- s4d:end -->` region.
> 2. **If found**: replace that entire region (both marker lines and
>    everything between them) in place with the fragment's current content.
>    This is what makes re-runs idempotent — the region never duplicates,
>    and content outside the markers is never touched.
> 3. **If not found**: append the fragment to the end of the target location
>    (preceded by a blank line if the target doesn't already end in one).

Apply this to two different kinds of target:

**4a. Template files** (plain Markdown — the easy case).
For each of `design` / `specs` whose template was located in Step 3, apply
the rule with:
- target = the template file itself (e.g.
  `openspec/schemas/<name>/templates/design.md`)
- fragment = `${CLAUDE_PLUGIN_ROOT}/assets/templates/design.ddd.md` (for
  `design`) or `.../spec.ddd.md` (for `specs`)

**4b. Instruction fields inside `schema.yaml`** (YAML block-scalar text —
requires care).
For each of `design` / `specs` / `apply` / `verify` whose instruction was
located in Step 3, apply the rule with:
- target = the **span of text that is that field's block-scalar value**:
  starting on the line after `instruction: |` or `instruction: >` (either
  block-scalar indicator may appear — OpenSpec's own tooling may have
  re-serialized the file, e.g. turning a `|` into a `>` on a prior fork; treat
  both the same), and ending just before the next line whose indentation is
  **less than or equal to** the `instruction:` key's own indentation (that
  next line is the following sibling key, such as `requires:`, or the next
  top-level key, or end of file).
- fragment = the matching `${CLAUDE_PLUGIN_ROOT}/assets/instructions/*.snippet.md`
  file (`design.snippet.md`, `specs.snippet.md`, `apply.snippet.md`,
  `verify.snippet.md`)
- **Indentation**: every line you insert (both marker lines and the fragment
  body) must be re-indented to match the surrounding block-scalar's existing
  indentation. A line indented less than the block will terminate the YAML
  scalar early and corrupt `schema.yaml` — check the file's actual
  indentation before writing, don't assume a fixed column count.

**Critical caution**: do not implement this by parsing `schema.yaml` with a
YAML library and re-dumping the whole document. A round-trip re-serializes
*every* field, not just the one you touched (confirmed behavior: OpenSpec's
own `schema fork` reformats `requires: [x]` to a multi-line list and can flip
`instruction: |` to `instruction: >`, rewrapping prose). Doing that yourself
on top produces large, unrelated diffs and risks corrupting content outside
the region you're supposed to leave alone. Edit the file's raw text directly
(read it, locate the bounded span described above, replace/append only
within it, write it back) instead.

**Skip + report.** For any of the four ids Step 3 marked as absent from the
base, skip both its template injection (if applicable) and its instruction
injection, and add it to the run report (Step 6) as skipped with the reason
("base has no `<id>` artifact"). This is not an error — OpenSpec's
`spec-driven` base, for example, has no `verify` artifact.

## Step 5 — Copy baked-in rule packs

1. **Validate the source packs first**: run
   `python3 ${CLAUDE_PLUGIN_ROOT}/assets/validate_rules.py`. This checks the
   plugin's own rule library (unique ids across `rules/core/` — discovered
   recursively through its `modeling/` + `implementation/` subfolders — plus all
   registry pack directories, every `Refines:` target resolves, every registry
   `dir` exists, core ids are bare and framework-pack ids are namespaced
   `<PACK>:…`, and every rule declares a `Severity` of `error`/`warn`/`info`) — it
   must print `ok` before you copy anything. If it reports `violation: ...` lines,
   STOP and report the violations; do not copy inconsistent rule packs into the
   adopter repo.
2. **Copy** each pack's whole directory, overwriting any existing copy (this is
   what makes rule-pack refresh idempotent):
   - `${CLAUDE_PLUGIN_ROOT}/assets/rules/core/` →
     `openspec/schemas/<name>/rules/core/` (recursively — preserve its
     `modeling/` and `implementation/` subfolders and all their `.md` files;
     always). The forked `design` instruction references `rules/core/modeling/`;
     `apply`/`verify` reference both subfolders — that per-phase wiring already
     lives in the injected snippets, so no extra step is needed here.
   - for each selected framework pack id, its `dir` from
     `assets/registry.yaml` (e.g. `rules/nestjs`) →
     `openspec/schemas/<name>/rules/<id>/` (all its `.md` files)

Note the scope of "idempotent" here: re-running adds newly selected packs and
refreshes existing copies to match the plugin's current pack content. It does
**not** remove a pack's copied file if the adopter deselects it on a later
run — that pruning is out of scope for this skill.

## Step 6 — Activate and validate

1. Set `openspec/config.yaml`'s `schema:` value to `<name>` (edit in place;
   leave the rest of the file, including its comments, untouched).
2. Run `openspec schema validate <name>`.
3. Report to the adopter:
   - the base forked, the schema name, and the packs applied (`core` +
     selected)
   - for each of the six injection sites from Step 4 (design template, specs
     template, design instruction, specs instruction, apply instruction,
     verify instruction): applied or skipped (with reason)
   - the rule-pack files copied
   - the **injection-site combination classification** (see below)
   - the `openspec schema validate <name>` result verbatim

### Injection-site combination contract

Classify the set of injection sites the base actually exposes into two tiers:

- **Hard error (STOP — do not partially modify the fork).** Injection is
  structurally impossible: the base has no artifact-by-id model to locate sites
  in, a targeted `instruction:` field is not a YAML block scalar (cannot be
  spliced), or **none** of the four sites (`design`/`specs` templates,
  `design`/`specs`/`apply`/`verify` instructions) is present. Report why and stop.
- **Warn + explain (PROCEED).** Sites are injectable but the available combination
  yields degenerate DDD — report the consequence rather than refuse, because the
  adopter owns their base schema. Examples: a `design` site without a `specs` site
  (the Ubiquitous Language glossary has no home, so `LANG-1` is inert); any
  authoring site without an `apply` site (rule packs are copied but never activated
  during implementation).

Governing principle: **forbid only what cannot be correctly executed; warn about
what runs but yields degenerate DDD.**

**Opt-in remediation.** When a warn is caused by a *missing artifact*, offer to
scaffold it — but only when the adopter explicitly requests a fix (an interactive
confirmation, or a `--fix` flag). Scaffolding a `design`/`specs` artifact creates
the template file carrying the s4d DDD marker section and registers the artifact in
`schema.yaml` with an instruction containing the s4d snippet; `apply`/`verify` get
the instruction. Remediation MUST NOT run automatically — absent an explicit
request, the default is warn-only.

If validation fails, surface the failure to the adopter rather than silently
leaving `config.yaml` pointed at a broken schema — but do not revert
`config.yaml` automatically; report and let the adopter decide (validation
failures at this point are almost always a pre-existing issue with the base
schema, not something this skill's injections caused, since injections only
ever add marker-wrapped content or copy files).
