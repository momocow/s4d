# Retrospective: ul-glossary-to-specs

> Written: 2026-07-12 (after verify passed)
> Commit range: `110f09a..2433c79` (this change)
> Worktree: `.claude/worktrees/s4d-openspec-adopt-plugin` (branch `ul-glossary-to-specs`)

---

## 0. Evidence

- **Commit range**: `7727613` (propose) → `2433c79` (implementation), 2 commits
- **Diff size**: +397 / -6 lines across 11 files (mostly the change artifacts)
- **Tasks done**: all (`- [ ]` → 0)
- **Active hours**: ~0.5
- **Subagent dispatches**: 0
- **New external dependencies**: none
- **Bugs post-merge**: none (not merged)
- **OpenSpec validate at archive**: pass (6/6)
- **Test coverage signal**: `validate_rules.py` → `ok`; OpenSpec tolerance test (§8 of verify)

Commit chain:

```
7727613 📝 Propose ul-glossary-to-specs change
2433c79 ♻️ Move UL glossary to a durable spec section; anchor LANG-1
```

---

## 1. Wins

- [evidence: verify §8] The design's only open question (does a top-level
  `## Ubiquitous Language` spec section validate?) was settled empirically with a
  tolerance test rather than assumed — 6/6 held with the section added.
- [evidence: D1, `Purpose` analogy] Framing the glossary as "another `## Purpose`"
  turned a fuzzy "durable specs layer" goal into a concrete, precedented shape and
  sidestepped fighting OpenSpec's requirement-delta sync.
- [evidence: LANG-1 reword] Closed the long-deferred `LANG-1` SSoT-anchor item that
  had been left dangling since the atomization cycle.

## 2. Misses

- 📌 [nit | evidence: D5] The glossary is not carried by `/opsx:sync` (only
  Requirements sync), so per-context glossaries are maintained by hand. Acceptable
  and matches `Purpose`, but worth revisiting if OpenSpec gains prose-section sync.

## 3. Plan deviations

| Plan task | What changed | Why |
|-----------|--------------|-----|
| 4.1 | CLAUDE.md / SKILL.md / snippets left unchanged | grep found no glossary-location references there; only README named a location |

## 4. Skill / workflow compliance

| Skill | Used |
|---|---|
| superpowers:brainstorming | ✓ (brainstorm.md; forks resolved with the user before artifacts) |
| superpowers:writing-plans | ✗ |
| superpowers:using-git-worktrees | ✓ (new branch off merged main) |
| superpowers:subagent-driven-development | ✗ |
| (transitive) superpowers:test-driven-development | ✗ |
| (transitive) superpowers:requesting-code-review | ✗ |
| superpowers:finishing-a-development-branch | ✓ (PR to follow) |

### Deliberately Skipped Skills

- **`superpowers:writing-plans` / `subagent-driven-development` / `test-driven-development` / `requesting-code-review`**
  - **What was skipped**: interactive planning, agentic execution, TDD, formal review.
  - **Why this cycle**: a small, well-scoped asset edit (two template fragments + one
    rule reword + docs) with a validator/OpenSpec gate as the behavioral test; the
    design forks were resolved with the user up front.
  - **How to prevent recurrence**: `one-off — schema boundary case`. Template/doc/rule-text
    edits with a validate gate and no runtime behavior don't warrant TDD/subagents; not a
    license to skip on behavior-changing work.

## 5. Surprises

- OpenSpec tolerated the extra top-level spec section with zero fuss — the
  requirement-centric validator simply ignores non-Requirement `##` sections
  (as it already does for `## Purpose`).

## 6. Promote candidates → long-term learning

- [ ] 📌 **When a "durable location" is needed, check whether an existing durable section (e.g. `## Purpose`) is the precedent before inventing a new artifact** → **One-off** (observation)
  > **Why**: the `Purpose` analogy (D1) collapsed a big design space into a simple, precedented answer.
  > **How to apply**: when a change needs new durable content, first ask "what existing durable thing is this like?" before designing new storage/sync.
- [ ] 📌 **Bounded-context-as-a-spec-grouping** — carry-forward enhancement (now noted in README) → **One-off / future**
  > **Why**: OpenSpec's flat capability list forces per-capability glossary duplication for multi-capability contexts.
  > **How to apply**: if OpenSpec gains a context grouping, host the shared glossary once per context and update `LANG-1`/`LANG-3`.
