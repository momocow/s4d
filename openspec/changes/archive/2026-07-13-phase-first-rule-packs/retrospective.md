# Retrospective: phase-first-rule-packs

> Written: 2026-07-13 (after verify passed)
> Commit range: `793e4d4..a4dae7a` (implementation); branch off `dba332e`
> Worktree: `propose-phase-first-rule-packs` (not yet merged)

---

## 0. Evidence

- **Commit range**: `dba332e..a4dae7a` (9 commits: 1 proposal, 1 D8 review, 6 task, 1 verify)
- **Diff size**: +1601 / -103 across 29 files
- **Tasks done**: 26/26
- **Active hours**: ~1 session (single continuous run)
- **Subagent dispatches**: n/a (inline execution — mechanical, no-test-suite change, per user's chosen mode)
- **New external dependencies**: none
- **Bugs encountered post-merge**: none (not yet merged)
- **OpenSpec validate state at archive**: pass (6/6 items)
- **Test coverage signal**: n/a (no unit-test suite) — validator `python3 assets/validate_rules.py` = `ok` is the harness

Commit chain (時序):

```
793e4d4 📝 Propose phase-first-rule-packs change
810a60b 🎨 Correct D8 severity split after review
9b0272e ♻️ Split core rules into modeling/ + implementation/
2f0508a 🔧 Discover rules recursively + validate severity
d0e3142 ✨ Reference rules per phase; make verify enforce by severity
382dff7 📝 Teach skill nested core, combo contract, remediation
92f8f54 📝 Document phase-first core layout + severity
23f4296 ✅ Verify phase-first-rule-packs end-to-end
a4dae7a ✅ Verify report: PASS
```

---

## 1. Wins

- [evidence: `9b0272e`] Relocated all 30 core rules into phase-first subfolders with **zero id loss** — pre/post id-set diff was empty, proving a content-preserving move.
- [evidence: `2f0508a` + validator `ok`] The recursive-discovery + severity checks were added to `validate_rules.py`, and the negative test (stripping a `Severity` line → `violation:`) confirmed the guard actually bites.
- [evidence: D8 review, `810a60b`] Reviewing the severity split before implementation caught a real defect (`ACL-1` unassigned → only 29/30 covered) and three policy-definition violations (`LANG-1`/`SVC-1` had checks but were `info`; `VO-3` had none but was `warn`) — fixed before any code was written.
- [evidence: `assets/rules/core/modeling/tactical.md` VO-3] Fixed a latent rule-pack gap: `VO-3` shipped with no `Check:` unlike its `ENT-2`/`AGG-3` siblings; added the parallel guard check.
- [evidence: `d0e3142`] Closed the original motivating finding — the design phase now consults `rules/core/modeling/`, so DDD modeling rules reach design, not just apply.

## 2. Misses

- 🟡 [painful | evidence: validator run after `9b0272e`] The plan under-enumerated scope: it assigned severities only to the 30 core rules, but the validator (correctly, per spec) enforces severity on **all** rules, so the nestjs pack's 19 rules failed until severities were added in `2f0508a`. Caught immediately by the validator, but the plan should have listed framework-pack severities up front.
- 🟡 [painful | evidence: two failed `git commit` heredocs] Multi-line commit messages via `$(cat <<'EOF')` hit a shell-quoting EOF error twice; switched to `-F <msgfile>`, which was reliable. Minor time loss.
- 📌 [nit | evidence: `verify.md` §3] Three delta specs remain unsynced until archive — expected, but means the PR only shows synced specs after the archive commit.

## 3. Plan deviations

| Plan task | What changed | Why |
|-----------|--------------|-----|
| 2.x | Added framework-pack (nestjs) severity assignment (new 2.4) | Validator enforces severity on all rules; plan only covered core |
| exec model | Inline instead of subagent-driven worktree | User chose the pragmatic mode for a mechanical, no-test-suite change |
| 6.3 | Real `openspec schema fork` not separately run | Fork is OpenSpec's own command; the change only affects the copied tree + snippets + validator, all verified via the recursive-copy simulation |

## 4. Skill / workflow compliance

| Skill                                            | Used |
|--------------------------------------------------|------|
| superpowers:brainstorming                        | Verbal (captured in brainstorm.md) |
| superpowers:writing-plans                        | Yes (plan.md) |
| superpowers:using-git-worktrees                  | No — reused existing worktree/branch (user chose inline) |
| superpowers:subagent-driven-development          | No — inline execution (user-selected) |
| (transitive) superpowers:test-driven-development | Adapted — validator as the RED/GREEN harness (no unit suite) |
| (transitive) superpowers:requesting-code-review  | Deferred — recommend `/code-review` on the diff before merge |
| gitmoji-commit                                   | Yes (all commits) |

## 5. Follow-ups

- Run `/code-review` on the full diff before merging (inline execution skipped the per-task code-review subagents).
- The D8 severity split is a first policy — revisit `error` membership (esp. `AGG-6`, whose reliable detection needs aggregate-root knowledge) once real adopter feedback exists.
- The `--fix` remediation and the preflight validator / CLI remain future direction (design D7 + non-goals).
