# Retrospective: restructure-rule-packs-as-folders

> Written: 2026-07-12 (after verify passed)
> Commit range: `46dcf33..adc5afc`
> Worktree: `.claude/worktrees/s4d-openspec-adopt-plugin` (PR #2, not yet merged)

---

## 0. Evidence

- **Commit range**: `46dcf33..adc5afc` (6 commits)
- **Diff size**: +696 / -134 lines across 21 files
- **Tasks done**: 20/20 (`grep -c '^- \[x\]' tasks.md` → 20, after consolidation sync)
- **Active hours**: ~1 (single session, interleaved with rule-authoring work)
- **Subagent dispatches**: 0 for this change (mechanical refactor done inline; the
  4 research/exploration subagents earlier in the session fed the *rule content*,
  not this restructure)
- **New external dependencies**: none
- **Bugs encountered post-merge**: none (not merged yet)
- **OpenSpec validate state at archive**: pass (6/6 items valid)
- **Test coverage signal**: `assets/validate_rules.py` → `ok` (the pack's own check)

Commit chain (時序):

```
84c8201 👔 Add CORE-9..13 DDD rules and refine CORE-4/6/8
abddac0 👔 Add NEST-7..10 and enrich NEST-2/3/6 from a DDD reference impl
0816626 📝 Propose restructure-rule-packs-as-folders change
04dbd0e ♻️ Restructure rule packs as per-pack folders
0e2b767 🎨 Aggregate rule files to eliminate single-rule packs
adc5afc 📝 Sync change artifacts to final consolidated rule-file layout
```

---

## 1. Wins

- [evidence: §0 validate 6/6, `validate_rules.py` ok] The id-keyed invariant made
  the file split safe: rules moved verbatim, ids stayed `CORE-1..13` / `NEST-1..10`,
  and the validator caught nothing because nothing semantic changed.
- [evidence: commit 04dbd0e diff — validator rewrite, no registry model churn] Making
  the validator glob a directory and enforce checks on the union kept the change
  small; registry needed only `file:` → `dir:`.
- [evidence: `verify.md` §3, delta spec unchanged across consolidation] Writing the
  delta spec filename-agnostic ("one or more `.md` files") meant the later 9→4 / 4→3
  consolidation (0e2b767) required zero spec edits.

## 2. Misses

- 🟡 [painful | evidence: commit 0e2b767 followed 04dbd0e] The first split (04dbd0e)
  produced 6 single-rule files; the anemia was only caught in review, forcing a
  second consolidation commit. A "no single-rule file" guideline up front would have
  produced the 4+3 layout directly.
- 📌 [nit | evidence: commits adc5afc] Planning artifacts (design/tasks/plan) had to
  be re-synced after the consolidation because the original split was baked into them
  as a concrete file list rather than a principle.

## 3. Plan deviations

| Plan task | What changed | Why |
|-----------|--------------|-----|
| 1.x / 2.x | 9 core + 4 nestjs files → 4 core + 3 nestjs | Consolidated to eliminate single-rule files (user review feedback) |

## 4. Skill / workflow compliance

| Skill                                            | Used |
|--------------------------------------------------|------|
| superpowers:brainstorming                        | ✓ (captured in brainstorm.md) |
| superpowers:writing-plans                        | ✗ |
| superpowers:using-git-worktrees                  | ✓ (worked in existing worktree) |
| superpowers:subagent-driven-development          | ✗ |
| (transitive) superpowers:test-driven-development | ✗ |
| (transitive) superpowers:requesting-code-review  | ✗ |
| superpowers:finishing-a-development-branch       | ✓ (pushed + PR #2) |

### Deliberately Skipped Skills

- **`superpowers:writing-plans`**
  - **What was skipped**: the interactive plan-authoring session; plan.md was authored
    directly.
  - **Why this cycle**: `/opsx:propose` ran as a one-shot "generate all artifacts" flow
    (invoked at commit 0816626); tasks.md was already micro-task granular, so opening a
    second interactive planning loop would have re-decomposed an already-decomposed list.
  - **How to prevent recurrence**: `scope-judgment rule` — when the opsx propose flow has
    already produced a granular tasks.md for a mechanical refactor, authoring plan.md
    directly (applying writing-plans principles) is the intended path; no schema change
    needed.
- **`superpowers:subagent-driven-development` / `test-driven-development` / `requesting-code-review`**
  - **What was skipped**: agentic task-by-task implementation, TDD, and formal code review.
  - **Why this cycle**: the change is a verbatim file relocation with a fixed invariant
    (id set unchanged); `assets/validate_rules.py` → `ok` is the complete behavioral test,
    and the human review that caught the anemia (commit 0e2b767) substituted for a formal
    review pass.
  - **How to prevent recurrence**: `one-off — schema boundary case`: TDD/subagent/review
    add little for a pure move whose only invariant is a grep-checkable id set. This is a
    boundary case because there is no runtime behavior to test-drive; it is not a general
    license to skip these skills on changes that touch behavior.

## 5. Surprises

- The main `ddd-rule-packs` spec required no restructuring beyond wording — the tactical
  rules being id-keyed (not path-keyed) meant "where a rule lives" was never part of the
  contract, only "which ids exist and what they require."

## 6. Promote candidates → long-term learning

- [ ] 🟡 **Rule/spec files should be grouped so each holds a cohesive multi-item group; avoid single-item files** → **Promote to project CLAUDE.md** (`CLAUDE.md` rule-pack authoring section)
  > **Why**: the first split (04dbd0e) created 6 anemic single-rule files, needing a second consolidation pass (0e2b767).
  > **How to apply**: when splitting a rule pack or spec into a folder, group by concept with ≥2 items per file; a one-item file is a signal to merge.

- [ ] 📌 **Keep delta specs filename-/path-agnostic when the change is a reorg** → **One-off** (observation)
  > **Why**: the filename-agnostic delta (commit 04dbd0e) survived the later consolidation with zero edits.
  > **How to apply**: reorg changes should assert *what exists* (ids, capabilities), not *which file holds it*.
