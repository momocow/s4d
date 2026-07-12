# Retrospective: atomize-rules-by-concept-prefix

> Written: 2026-07-12 (after verify passed)
> Commit range: `520a971..0708577` (this change; branch base `46dcf33`)
> Worktree: `.claude/worktrees/s4d-openspec-adopt-plugin` (PR #2, not yet merged)

---

## 0. Evidence

- **Commit range**: `520a971` (propose) → `0708577` (implementation), 2 commits
  for this change (predecessor `58fd4bb` added CORE-14, later re-keyed to ENT-2/AGG-3)
- **Diff size**: implementation commit re-keyed all rule files + validator + docs
- **Tasks done**: 22/22
- **Active hours**: ~0.5 (single session)
- **Subagent dispatches**: 0
- **New external dependencies**: none
- **Bugs encountered post-merge**: none (not merged)
- **OpenSpec validate state at archive**: pass (6/6)
- **Test coverage signal**: `assets/validate_rules.py` → `ok`

Commit chain (this change):

```
520a971 📝 Propose atomize-rules-by-concept-prefix change
0708577 ♻️ Re-key DDD rules by concept prefix and atomize bundled rules
```

---

## 1. Wins

- [evidence: §0 validate 6/6, 40 ids, zero `CORE-`/`NEST-` residue] The full
  old→new id map baked into design.md §D2/§D3 made apply mechanical — every
  clause had a predetermined destination, so the re-key was transcription, not
  redesign.
- [evidence: `NEST:ENT-1` format] Namespaced framework ids (`<PACK>:<CONCEPT>-<n>`)
  keep pack identity while giving each concept its own refinable namespace;
  `Refines:` reads naturally cross-pack (`NEST:ENT-1 → ENT-1`).
- [evidence: REPO-2 added, NEST:REPO-1 refines it] Promoting the dependency-
  inverted repository rule from the nestjs pack into core closed a real gap the
  user surfaced, and slotted cleanly into the new `REPO` concept.

## 2. Misses

- 🟡 [painful | evidence: first validator run] The namespace derivation used the
  full uppercased pack id (`NESTJS:`) while the rules (and the agreed format) used
  the 4-char `NEST:`. Caught immediately by `validate_rules.py`, fixed by reusing
  the original 4-char prefix derivation. A one-line spec of the derivation in
  design.md §D5 would have pre-empted it.

## 3. Plan deviations

| Plan task | What changed | Why |
|-----------|--------------|-----|
| 3.3 | namespace derived as 4-char prefix, not full pack id | match the agreed `NEST:` format |

## 4. Skill / workflow compliance

| Skill                                            | Used |
|--------------------------------------------------|------|
| superpowers:brainstorming                        | ✓ (brainstorm.md) |
| superpowers:writing-plans                        | ✗ |
| superpowers:using-git-worktrees                  | ✓ |
| superpowers:subagent-driven-development          | ✗ |
| (transitive) superpowers:test-driven-development | ✗ |
| (transitive) superpowers:requesting-code-review  | ✗ |
| superpowers:finishing-a-development-branch       | ✓ (PR #2) |

### Deliberately Skipped Skills

- **`superpowers:writing-plans` / `subagent-driven-development` / `test-driven-development` / `requesting-code-review`**
  - **What was skipped**: interactive planning session, agentic task-by-task
    execution, TDD, formal review.
  - **Why this cycle**: a mechanical id re-key with a fixed old→new mapping and a
    grep-checkable invariant (40 ids, no `CORE-`/`NEST-` residue, validator `ok`).
    `validate_rules.py` is the behavioral test; the user's own iterative review
    across the session substituted for a formal review pass.
  - **How to prevent recurrence**: `one-off — schema boundary case`. A pure
    id/content re-key with a deterministic mapping and a validator gate has no
    runtime behavior to test-drive; not a license to skip on behavior-changing work.

## 5. Surprises

- The `ddd-rule-packs` main spec needed only wording changes — because it never
  enumerated rules by concept beyond the id-format sentence, re-keying was a
  localized edit, not a rewrite.

## 6. Promote candidates → long-term learning

- [ ] 🟡 **Specify derived identifiers (prefixes/namespaces) exactly in the design, incl. length/casing** → **Promote to project CLAUDE.md** (rule-pack authoring)
  > **Why**: the `NESTJS:` vs `NEST:` mismatch (§2) came from leaving the derivation implicit.
  > **How to apply**: when a scheme derives an id/namespace from another field, pin the exact transform (strip/upper/first-N) in the design before implementing.

- [ ] 📌 **A complete old→new mapping table turns a rename into transcription** → **One-off** (observation)
  > **Why**: design.md §D2/§D3 made the 40-rule re-key mechanical and verifiable.
  > **How to apply**: for any bulk rename/re-key, author the full mapping in the design artifact first.
