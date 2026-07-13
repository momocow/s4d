# Phase-First Rule Packs Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Reorganize the `core` DDD rule pack into phase-first subfolders so the design phase consults only framework-agnostic modeling rules, make rule discovery recursive, add a per-rule `Severity` that gates verify enforcement, wire per-phase rule referencing, and give the four injection sites a two-tier combination contract with opt-in remediation for missing sites.

**Architecture:** Pure static-asset reorganization plus a validator tweak and marker-region snippet rewrites. Rule *content* is unchanged — only its file location and the instructions that reference it. No runtime code, no application source.

**Tech Stack:** Markdown rule files, `assets/validate_rules.py` (Python 3 + PyYAML), OpenSpec CLI (`openspec schema fork` / `validate`).

## Global Constraints

- Rule text is copied **verbatim** during relocation — the *only* permitted change
  to a rule is adding one `- **Severity:** error | warn | info` line (per the D8 policy).
- Core ids stay **bare** `<CONCEPT>-<n>`; framework ids stay `NEST:*`. Ids never change.
- Every rule (core + framework) MUST declare a `Severity` from `{error, warn, info}`.
- Verification signal: `python3 assets/validate_rules.py` MUST print `ok`. There is no unit-test suite.
- Snippet edits stay inside `<!-- s4d:begin --> … <!-- s4d:end -->` markers.
- Commits use gitmoji (see `.claude/skills/gitmoji-commit`), one emoji at subject start.

---

### Task 1: Relocate core rules into phase-first subfolders

**Files:**
- Create: `assets/rules/core/modeling/language.md`, `.../modeling/tactical.md`, `.../modeling/aggregates.md`, `.../modeling/events.md`, `.../modeling/repositories.md`, `.../modeling/coupling.md`
- Create: `assets/rules/core/implementation/layering.md`, `.../implementation/behavior.md`
- Delete: `assets/rules/core/design.md`, `.../model.md`, `.../aggregates.md`, `.../lifecycle.md`

**Interfaces:**
- Produces: a `core` tree whose combined id set is exactly the pre-change 30 ids (`ENT-1,2 VO-1..4 SVC-1 AGG-1..7 REPO-1,2 EVT-1..5 LANG-1..3 ACL-1 DEP-1,2 CQS-1..3`), each defined once.

- [ ] **Step 1: Snapshot the current id+text set**

```bash
cd /Users/chengke/Workspace/s4d/.claude/worktrees/s4d-openspec-adopt-plugin
grep -rhoE '^### [A-Za-z:]+-[0-9]+' assets/rules/core/ | sort -u > /tmp/core-ids-before.txt
wc -l /tmp/core-ids-before.txt   # expect 30
```

- [ ] **Step 2: Create the two subfolders**

```bash
mkdir -p assets/rules/core/modeling assets/rules/core/implementation
```

- [ ] **Step 3: Write the six modeling files (verbatim rule blocks)**

Copy each rule's full block (`### <ID>: …` through its `- **Source:**` line) verbatim from the current source file into the destination. Source → destination map:

| Rule id(s) | From (current file) | To |
|---|---|---|
| LANG-1, LANG-2, LANG-3, ACL-1 | `design.md` | `modeling/language.md` |
| ENT-1, ENT-2, VO-1, VO-2, VO-3, VO-4, SVC-1 | `model.md` | `modeling/tactical.md` |
| AGG-1, AGG-2, AGG-3, AGG-5, AGG-6, AGG-7 | `aggregates.md` | `modeling/aggregates.md` |
| EVT-1, EVT-2, EVT-4, EVT-5 | `lifecycle.md` | `modeling/events.md` |
| REPO-1 | `lifecycle.md` | `modeling/repositories.md` |
| DEP-2 | `design.md` | `modeling/coupling.md` |

Preserve the `<!-- Rule entry format: … -->` doc comment (currently atop `aggregates.md`) at the top of `modeling/aggregates.md`, and add the required `- **Severity:** <error | warn | info>` line to its documented rule shape.

- [ ] **Step 4: Write the two implementation files (verbatim rule blocks)**

| Rule id(s) | From | To |
|---|---|---|
| DEP-1 | `design.md` | `implementation/layering.md` |
| REPO-2 | `lifecycle.md` | `implementation/layering.md` |
| CQS-1, CQS-2, CQS-3 | `design.md` | `implementation/behavior.md` |
| EVT-3 | `lifecycle.md` | `implementation/behavior.md` |
| AGG-4 | `aggregates.md` | `implementation/behavior.md` |

- [ ] **Step 4b: Fix the VO-3 check gap, then add a `Severity` to every rule**

First, add the missing `- **Check:**` to `VO-3` (it lacks one; its siblings `ENT-2`/`AGG-3` have the parallel guard check):

```
- **Check:** a value-object constructor or factory that assigns its fields with no validation guard → warn
```

Then insert a `- **Severity:** <value>` line into each rule block (place it just after the `- **Rule:**` line). Assign per the reviewed D8 policy:

```
error : VO-2, EVT-2, DEP-1, REPO-2, AGG-6
warn  : AGG-5, ENT-2, AGG-3, AGG-4, SVC-1, EVT-5, LANG-1, LANG-2, DEP-2, ACL-1, CQS-1, CQS-3, VO-3
info  : ENT-1, VO-1, VO-4, AGG-1, AGG-2, AGG-7, REPO-1, EVT-1, EVT-3, EVT-4, LANG-3, CQS-2
```

Verify every one of the 30 core rules now has exactly one `Severity:` line:

```bash
grep -rc '^- \*\*Severity:\*\*' assets/rules/core/  # each file's count == its rule count
grep -rhoE '^- \*\*Severity:\*\* (error|warn|info)$' assets/rules/core/ | wc -l  # expect 30
```

- [ ] **Step 5: Delete the old flat files**

```bash
git rm assets/rules/core/design.md assets/rules/core/model.md assets/rules/core/aggregates.md assets/rules/core/lifecycle.md
```

- [ ] **Step 6: Verify no id was lost, added, or changed**

```bash
grep -rhoE '^### [A-Za-z:]+-[0-9]+' assets/rules/core/ | sort -u > /tmp/core-ids-after.txt
diff /tmp/core-ids-before.txt /tmp/core-ids-after.txt && echo "ID SET UNCHANGED"
```
Expected: `ID SET UNCHANGED` (empty diff). Note: the validator can't run green yet — discovery is still non-recursive; that is Task 2.

- [ ] **Step 7: Commit**

```bash
git add assets/rules/core
git commit -m "$(cat <<'EOF'
♻️ Split core rules into modeling/ + implementation/

Relocate the core DDD rule pack into phase-first subfolders so the
design phase can load framework-agnostic modeling rules only. Rule
wording is unchanged except a required Severity line added to each
(governs verify enforcement). Validator goes recursive next commit.

Co-Authored-By: Claude Opus 4.8 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

### Task 2: Make rule discovery recursive

**Files:**
- Modify: `assets/validate_rules.py` (the `md_files` helper, ~line 50-52; module docstring ~line 5-8)

**Interfaces:**
- Consumes: the nested `core` tree from Task 1.
- Produces: a validator that finds `.md` files at any depth under a rules directory.

- [ ] **Step 1: Confirm the validator currently fails on the nested tree**

Run: `python3 assets/validate_rules.py`
Expected: FAIL — `violation: core rules directory not found or empty` (because `glob("*.md")` finds nothing directly under `rules/core/`).

- [ ] **Step 2: Change `md_files` to recurse**

Replace the helper body:

```python
def md_files(directory: Path):
    """Return the sorted list of `.md` files under directory (recursively)."""
    return sorted(directory.rglob("*.md"))
```

- [ ] **Step 2b: Validate that every rule declares a severity**

Add a severity parser + check. Sketch (mirror the existing `parse_ids`/`register_ids` pattern; run it for every `.md` in `rule_files`):

```python
SEVERITY_RE = re.compile(r"^-\s*\*\*Severity:\*\*\s*(\S+)", re.IGNORECASE)
ALLOWED_SEVERITIES = {"error", "warn", "info"}

def parse_severities(path: Path):
    """Return {rule_id: severity_or_None} for each '### <ID>:' block in path."""
    result, current = {}, None
    for line in path.read_text(encoding="utf-8").splitlines():
        header = ID_HEADER_RE.match(line)
        if header:
            current = header.group(1)
            result.setdefault(current, None)
            continue
        if current is None:
            continue
        m = SEVERITY_RE.match(line.strip())
        if m:
            result[current] = m.group(1).strip().lower()
    return result

# in main(), after ids are registered, for each rule file:
#   for rid, sev in parse_severities(f).items():
#       if sev is None:
#           violations.append(f"{rid} in {f}: missing **Severity:**")
#       elif sev not in ALLOWED_SEVERITIES:
#           violations.append(f"{rid} in {f}: invalid severity {sev!r} "
#                             f"(allowed: {sorted(ALLOWED_SEVERITIES)})")
```

- [ ] **Step 3: Update the module docstring**

In the top docstring, change the `assets/rules/core/*.md` line to note the nested layout, e.g.:

```
  - assets/rules/core/**/*.md            (phase-first subfolders: modeling/,
                                          implementation/; ### <CONCEPT>-<n> entries)
```

- [ ] **Step 4: Run the validator green**

Run: `python3 assets/validate_rules.py`
Expected: PASS — prints `ok` (unique ids across the tree, all `Refines:` resolve, framework ids namespaced).

- [ ] **Step 5: Commit**

```bash
git add assets/validate_rules.py
git commit -m "$(cat <<'EOF'
🔧 Discover rules recursively + validate severity

Nesting core rules under modeling/ + implementation/ made the flat
glob("*.md") find nothing. Switch to rglob so nested phase folders are
found; framework packs (flat) keep validating. Also require every rule
to declare a Severity from {error, warn, info}.

Co-Authored-By: Claude Opus 4.8 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

### Task 3: Rewrite instruction snippets for per-phase referencing

**Files:**
- Modify: `assets/instructions/design.snippet.md`, `.../apply.snippet.md`, `.../verify.snippet.md`

**Interfaces:**
- Produces: `design` → references `rules/core/modeling/`; `apply`/`verify` → reference modeling + implementation + packs. Keeps the already-corrected `DEP-1`/`VO-2` warning ids.

- [ ] **Step 1: Rewrite `design.snippet.md`**

```markdown
<!-- s4d:begin -->
Complete the injected DDD template sections in this design. Before modeling,
read this schema's framework-agnostic modeling rules in `rules/core/modeling/*.md`
(bare concept-prefixed ids such as ENT-1, VO-2, AGG-5) — they govern the
aggregates, entities/value-objects, events, context map and ubiquitous language
this design defines. Ensure all entity and value-object names are aligned with
the `## Ubiquitous Language` glossary to maintain consistency across the codebase.
<!-- s4d:end -->
```

- [ ] **Step 2: Rewrite `apply.snippet.md`**

```markdown
<!-- s4d:begin -->
Before implementing, read the DDD rule packs in this schema's `rules/` directory:
always apply the core pack — both `rules/core/modeling/*.md` and
`rules/core/implementation/*.md` (bare concept-prefixed ids such as ENT-1, VO-2,
AGG-5); apply each copied framework pack (`rules/<pack>/*.md` — namespaced ids
such as NEST:ENT-1). When a framework rule REFINES a core rule, the refinement
takes precedence.
<!-- s4d:end -->
```

- [ ] **Step 3: Rewrite `verify.snippet.md`**

```markdown
<!-- s4d:begin -->
### DDD conformance (severity-gated)
- Render every active rule id **with its severity** as a reviewer checklist: the
  core pack (`rules/core/modeling/*.md` + `rules/core/implementation/*.md`) plus
  each selected framework pack (`rules/<pack>/*.md`).
- Cheap checks: domain-layer file importing a framework/infra package → DEP-1;
  value-object class exposing a setter → VO-2.
- Enforcement: a detected violation of an `error`-severity rule BLOCKS verify;
  `warn`/`info` violations are reported but do NOT block.
<!-- s4d:end -->
```

- [ ] **Step 4: Sanity-check markers + no phantom refs**

```bash
grep -c 's4d:begin\|s4d:end' assets/instructions/{design,apply,verify}.snippet.md
grep -rn 'CORE-\|core\.md\|frameworks/' assets/instructions/ || echo "clean"
```
Expected: each file reports 2 marker lines; `clean`.

- [ ] **Step 5: Commit**

```bash
git add assets/instructions
git commit -m "$(cat <<'EOF'
✨ Reference rules per phase in injected snippets

design now points at rules/core/modeling/ (fixing that the design phase
never consulted the rule packs); apply/verify point at modeling +
implementation + framework packs.

Co-Authored-By: Claude Opus 4.8 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

### Task 4: Update the skill's copy + combination-report behavior

**Files:**
- Modify: `skills/adopt-openspec/SKILL.md` (asset list ~line 20-31; Step 3/4 references; Step 5 copy; Step 6 report)

**Interfaces:**
- Consumes: the nested `core` layout and per-phase snippets from Tasks 1-3.
- Produces: skill instructions that reference modeling-only at design, classify injection-site combinations (hard-error vs warn), and offer opt-in remediation for a missing site.

- [ ] **Step 1: Update the asset list**

In the `${CLAUDE_PLUGIN_ROOT}` asset block, change the core line to reflect subfolders:

```
${CLAUDE_PLUGIN_ROOT}/assets/rules/core/modeling/*.md          # core modeling rules (design + apply + verify)
${CLAUDE_PLUGIN_ROOT}/assets/rules/core/implementation/*.md    # core impl rules (apply + verify only)
```

- [ ] **Step 2: Confirm Step 5 (copy) preserves the subfolders**

Ensure Step 5's core-copy is a plain recursive directory copy that preserves the `modeling/` and `implementation/` subfolders in the destination `schemas/<name>/rules/core/`. No clean-replace is needed — the plugin is unpublished, so no fork with the old flat layout exists.

- [ ] **Step 3: Note per-phase referencing in Step 4b**

Where Step 4b describes the instruction snippets, note that the `design` snippet references `rules/core/modeling/` while `apply`/`verify` reference the full set — so the injected text differs by phase (source of truth is the snippet files).

- [ ] **Step 4: Add the injection-site combination contract to Step 6**

Add a subsection to Step 6's reporting: classify the located sites into (a) **hard error** — no artifact-by-id model, an instruction field that is not a block scalar, or none of the four sites present → STOP without partially modifying the fork; (b) **warn + explain** — injectable but degenerate (e.g. `design` without `specs` → glossary orphaned, `LANG-1` inert; any authoring site without `apply` → rules copied but never activated). Surface the classification verbatim in the run report. State the principle: forbid only what cannot be executed; warn about what runs but yields degenerate DDD.

- [ ] **Step 4b: Add opt-in remediation to Step 6**

When a warn-tier consequence is a **missing artifact** and the adopter explicitly requests a fix (`--fix` flag / interactive confirm), the skill scaffolds the missing artifact: for `design`/`specs`, create the template file carrying the s4d DDD marker section and register the artifact in `schema.yaml` with an instruction containing the s4d snippet; for `apply`/`verify`, add the instruction. Document that this is **opt-in and never automatic** — default is warn-only, so s4d never adds a workflow phase the adopter didn't request.

- [ ] **Step 5: Commit**

```bash
git add skills/adopt-openspec/SKILL.md
git commit -m "$(cat <<'EOF'
📝 Teach skill nested core, combo contract, remediation

SKILL.md: nested core asset paths; Step 6 classifies injection-site
combinations (hard-error vs warn-and-explain) and offers opt-in
remediation to scaffold a missing artifact on explicit request.

Co-Authored-By: Claude Opus 4.8 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

### Task 5: Update repo docs

**Files:**
- Modify: `CLAUDE.md` (plugin overview asset list; "How to add a new framework pack")
- Modify: `todo.md` (mark items 2 & 3 routed to this change)

**Interfaces:**
- Produces: docs consistent with the nested core layout and design=modeling-only consumption.

- [ ] **Step 1: Update CLAUDE.md asset descriptions**

Change the `assets/rules/core/*.md` description to name the `modeling/` + `implementation/` subfolders and state that design consumes modeling only while apply/verify consume all. Document the required `- **Severity:** error | warn | info` field in the rule entry format and that `error`-severity rules block verify. In "How to add a new framework pack," note framework packs stay flat (only `core` is phase-split) and every pack rule must declare a severity.

- [ ] **Step 2: Update todo.md**

Mark items 2 and 3 as routed into change `phase-first-rule-packs`.

- [ ] **Step 3: Commit**

```bash
git add CLAUDE.md todo.md
git commit -m "$(cat <<'EOF'
📝 Document phase-first core rule layout

Co-Authored-By: Claude Opus 4.8 (1M context) <noreply@anthropic.com>
EOF
)"
```

---

### Task 6: End-to-end verification

**Files:** none (verification only)

**Interfaces:**
- Consumes: everything above.

- [ ] **Step 1: Validator green**

Run: `python3 assets/validate_rules.py`
Expected: `ok`.

- [ ] **Step 2: Fork/copy smoke test in a scratch dir**

In a throwaway OpenSpec dir, fork a base schema and simulate the Step 5 copy (or run the skill). Confirm:

```bash
# after copy:
test -d schemas/<name>/rules/core/modeling && test -d schemas/<name>/rules/core/implementation && echo "SUBFOLDERS PRESENT"
grep -q 'rules/core/modeling' <design instruction location> && echo "DESIGN=MODELING"
grep -q 'implementation' <apply instruction location> && echo "APPLY=ALL"
```
Expected: `SUBFOLDERS PRESENT`, `DESIGN=MODELING`, `APPLY=ALL`.

- [ ] **Step 3: Severity is validated and verify is severity-gated**

Negative test — a rule missing its severity must fail validation:

```bash
# temporarily strip one Severity line and confirm the validator objects
python3 assets/validate_rules.py   # after restoring: prints ok
```
Expected: with a severity removed → a `violation:` line naming the rule; restored → `ok`.

Confirm the injected verify instruction is severity-gated:

```bash
grep -q 'severity-gated' <verify instruction location> && echo "SEVERITY-GATED"
grep -q 'BLOCKS verify' <verify instruction location> && echo "ENFORCES"
```
Expected: `SEVERITY-GATED`, `ENFORCES`.

- [ ] **Step 4: Schema + change validation**

```bash
openspec schema validate <name>            # report result verbatim
openspec validate --change phase-first-rule-packs --strict 2>&1 || openspec validate phase-first-rule-packs 2>&1
```
Expected: schema validation result reported; change specs parse without error.

- [ ] **Step 5: Final commit if any doc/verify tweaks were needed**

```bash
git status --short   # commit any remaining tracked changes with an appropriate gitmoji
```
