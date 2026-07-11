# Retrospective: s4d-openspec-adopt-plugin

> Written: 2026-07-11 (after verify passed)
> Commit range: `60e8bd2..6ae9843`
> Worktree: `.claude/worktrees/s4d-openspec-adopt-plugin` (pre-PR)

---

## 0. Evidence

- **Commit range**: `60e8bd2..6ae9843` (11 commits; 1 planning + 8 task + 1 final-fix + 1 tasks-checkbox)
- **Diff size**: +1685 lines across 30 files (net additive; `src/` stub removed)
- **Tasks done**: 23/23 (`grep -cE '^\s*- \[x\]' tasks.md` → 23; 0 remaining)
- **Active hours**: ~1 (single continuous apply session)
- **Subagent dispatches**: 19 — 9 implementers (T1–T9), 8 task reviewers (T1–T8; T9 had no diff, controller-assessed from evidence report), 1 final whole-branch review (opus), 1 final-fix subagent
- **New external dependencies**: none (validator uses Python stdlib + PyYAML, already available; no repo dependency manifest added)
- **Bugs encountered post-merge**: none (not yet merged)
- **OpenSpec validate state at archive**: pass (`openspec validate --all` → 1/1 valid)
- **Test coverage signal**: n/a for unit frameworks; validation is `assets/validate_rules.py` (id/refine/prefix checks, TDD RED→GREEN evidenced) + Task 9 executed E2E fixtures (A/B/C pass)

Commit chain (時序):

```
909de1e 📝 Add s4d-openspec-adopt-plugin planning artifacts
9bc1fdc 🎉 Scaffold s4d Claude Code plugin layout
7b09099 ✨ Add framework-agnostic DDD core rule pack (CORE-1..8)
c55de9e ✨ Add NestJS DDD rule pack and framework registry
c67b5a8 ✅ Add rule-pack id/refine validator
deff07a ✨ Add DDD design and spec template fragments
21394c4 ✨ Add DDD instruction snippets (design/specs/apply/verify)
e753954 ✨ Add adopt-openspec skill
bf0146a 📝 Fold legacy stub into assets and document the plugin
cd4dfd8 🐛 Make apply snippet name-agnostic; note requires is unwired
6ae9843 ✅ Mark all implementation tasks complete
```

---

## 1. Wins

- [evidence: §0 validate 1/1; Task 9 fixtures A/B/C] The core value — an idempotent fork-and-inject skill — was proven end-to-end: forking both `spec-driven` and `superpowers-bridge` produced schemas that pass `openspec schema validate`, and a byte-identical re-run confirmed idempotency.
- [evidence: c67b5a8 validate_rules.py] The one piece of real logic (the rule-pack validator) landed correct on first review: cross-pack id uniqueness, refine resolution, and a deliberately-robust regex that skips the template comment block. The final reviewer independently re-ran it (`ok`).
- [evidence: e753954 SKILL.md] The skill correctly anticipated the real hazard the implementer discovered live — `openspec schema fork` reformats YAML (`|`→`>`) — and prescribes raw-text marker edits instead of a YAML round-trip. This is the difference between a skill that works and one that silently corrupts the fork.
- [evidence: cd4dfd8] The final whole-branch review (opus) caught a genuine shipped-artifact bug (unresolved `<name>` placeholder in apply.snippet.md) that all 8 per-task reviews missed because it only surfaces at the cross-artifact level — vindicating the two-tier review design.

## 2. Misses

- 🟡 [painful | evidence: worktree branched fresh from origin/main] The worktree was created *before* the planning artifacts were committed, so they weren't present in the fresh branch; the controller had to copy `openspec/changes/...` (and `src/`) into the worktree and commit them manually. A smoother flow commits planning artifacts on main (or the branch) before worktree creation.
- 📌 [nit | evidence: Task 9 Fixture D] Add-a-second-pack was inspection-only, not executed — only the `nestjs` pack exists, so the multi-pack injection path has no executed test. Real coverage arrives with the second framework pack.
- 📌 [nit | evidence: T4 review] `validate_rules.py` is not `chmod +x` despite a shebang, and its `PREFIX_LEN=4` pack-id→prefix heuristic is fragile (e.g. `django` vs `djangorm` would collide). Harmless today (one pack), worth revisiting at pack #2.

## 3. Plan deviations

| Plan task | What changed | Why |
|-----------|--------------|-----|
| (pre-Task 1) | Copied planning artifacts + `src/` into the fresh worktree and committed | Worktree branched from clean origin/main; uncommitted planning files weren't carried over |
| 1.2 | Added `.gitkeep` files to empty skeleton dirs | git does not track empty directories; needed so the skeleton commits |
| 7 (Step 2) | Skill adds a check-before-fork / never-`--force` guard | Required to satisfy the idempotent-re-run spec (a literal re-fork would wipe prior injections) — a correct addition, not scope creep |
| 8.1 | Fold-verification diffed the stub against OpenSpec's shipped `spec-driven` template | Confirmed the stub was generic boilerplate with no DDD content to lose |

## 4. Skill / workflow compliance

| Skill                                            | Used |
|--------------------------------------------------|------|
| superpowers:brainstorming                        | ✓    |
| superpowers:writing-plans                        | ✓    |
| superpowers:using-git-worktrees                  | ✓    |
| superpowers:subagent-driven-development          | ✓    |
| (transitive) superpowers:test-driven-development | ✓ (validator + fixture RED/GREEN evidence) |
| (transitive) superpowers:requesting-code-review  | ✓ (per-task reviews + final whole-branch review) |
| superpowers:finishing-a-development-branch       | ⏳ pending (PR is the last step) |

### Deliberately Skipped Skills

None. (finishing-a-development-branch is not skipped — it is the next step after archive.)

## 5. Surprises

- `openspec schema fork` does not preserve YAML block-scalar style — it rewrites `instruction: |` to `instruction: >` and reflows inline lists. Discovered live during Task 7; it directly shaped the skill's "edit raw text, never round-trip YAML" instruction.
- Folded (`>`) block scalars collapse an injected multi-line snippet onto one physical line when the YAML is parsed. Cosmetic for an LLM consumer (markers + text survive as raw text, and re-injection stays idempotent), but a real readability degradation worth knowing.

## 6. Promote candidates → long-term learning

- [ ] 🟡 **Commit planning artifacts before creating the worktree** → **Promote to project CLAUDE.md** (OpenSpec/apply routing section)
  > **Why**: This cycle's worktree branched fresh from origin/main and the uncommitted `openspec/changes/...` artifacts were absent, forcing a manual copy+commit into the worktree.
  > **How to apply**: At the start of `/opsx:apply` under superpowers-bridge, commit (or stash→branch) the change's planning artifacts before invoking using-git-worktrees, so the feature branch carries them.

- [ ] 📌 **Rule-pack prefix mapping needs a real rule before pack #2** → **One-off / carry-forward**
  > **Why**: `PREFIX_LEN=4` (uppercase first 4 chars of pack id) is a placeholder heuristic that works only because `nestjs`→`NEST` is the sole case; `django`/`djangorm` would collide.
  > **How to apply**: When adding the second framework pack, replace the heuristic with an explicit `prefix:` field in `registry.yaml` (and validate against it).

- [ ] 📌 **`openspec schema fork` reformats YAML — never round-trip a forked schema.yaml** → **Promote to skill** (already encoded in `adopt-openspec` SKILL.md; keep if the skill is extracted/reused)
  > **Why**: fork rewrites `|`→`>` and reflows lists; a YAML load+dump injection would corrupt the fork.
  > **How to apply**: Any tooling that edits a forked OpenSpec schema.yaml must edit raw text within marker regions, not parse-and-serialize.
