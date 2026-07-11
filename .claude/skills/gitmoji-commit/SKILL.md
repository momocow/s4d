---
name: gitmoji-commit
description: Use when creating a git commit in this repo — staging changes, writing a commit message, or asked to "commit". This project uses gitmoji (an emoji-prefixed subject) instead of Conventional Commits (no feat:/fix:/chore: prefixes).
allowed-tools: Bash(git:*)
metadata:
  author: s4d
  version: "1.0"
---

# Gitmoji Commit

## Overview

This repo commits with **[gitmoji](https://gitmoji.dev/)**, not Conventional Commits. Every commit subject **starts with a single emoji** that signals the *intent* of the change. There is **no** `feat:` / `fix:` / `chore:` type prefix — the emoji replaces it.

## Format

```
<emoji> <imperative subject, ≤50 chars>

<optional body: what changed and WHY>

Co-Authored-By: Claude Opus 4.8 (1M context) <noreply@anthropic.com>
```

- **One emoji, at the very start**, followed by a space, then the subject.
- Use the **Unicode emoji** (e.g. `✨`), not the `:shortcode:` — it renders everywhere including GitHub.
- Subject is **imperative mood** ("Add", "Fix", "Remove"), no trailing period.
- Optional scope in parentheses: `✨ (auth) Add password reset flow`.
- Keep the AI co-author trailer on commits you author.

**Example:**
```
✨ Add domain event dispatcher to order aggregate

Orders now publish OrderPlaced on confirmation so downstream
contexts can subscribe without coupling to the order module.

Co-Authored-By: Claude Opus 4.8 (1M context) <noreply@anthropic.com>
```

## Workflow

1. **Commit only when the user asks.** If on the default branch (`main`), create a branch first.
2. **Review what's staged:** `git status` and `git diff --staged` (stage with `git add` as needed).
3. **Pick ONE emoji** matching the change's primary intent (see Quick reference below; full list in `gitmojis.md`). If a change spans intents, that's a signal to split into atomic commits.
4. **Write** the subject + optional body per Format above.
5. **Commit** with a heredoc so the multi-line message is preserved:
   ```bash
   git commit -m "$(cat <<'EOF'
   ✨ Add order confirmation flow

   Co-Authored-By: Claude Opus 4.8 (1M context) <noreply@anthropic.com>
   EOF
   )"
   ```

## Quick reference (most common)

| Emoji | Shortcode | Use for |
|-------|-----------|---------|
| ✨ | `:sparkles:` | New feature |
| 🐛 | `:bug:` | Bug fix |
| ♻️ | `:recycle:` | Refactor (no behavior change) |
| 🎨 | `:art:` | Improve code structure / format |
| ⚡️ | `:zap:` | Performance |
| 📝 | `:memo:` | Documentation |
| ✅ | `:white_check_mark:` | Add / update / pass tests |
| 🧪 | `:test_tube:` | Add a *failing* test (TDD red) |
| 🔧 | `:wrench:` | Config files |
| 🔥 | `:fire:` | Remove code or files |
| 💥 | `:boom:` | Breaking change |
| 🚧 | `:construction:` | Work in progress |
| ⬆️ / ⬇️ | `:arrow_up:` / `:arrow_down:` | Upgrade / downgrade deps |
| ➕ / ➖ | `:heavy_plus_sign:` / `:heavy_minus_sign:` | Add / remove a dependency |
| 🏗️ | `:building_construction:` | Architectural change |
| 👔 | `:necktie:` | Business/domain logic |
| ✏️ | `:pencil2:` | Fix typos |
| ⏪️ | `:rewind:` | Revert |
| 🎉 | `:tada:` | Begin a project |

**Full list of all 75 gitmojis → [`gitmojis.md`](gitmojis.md).** Search it when none of the above fits.

## Common mistakes

- ❌ Conventional-commit prefix: `feat: ✨ add X` → ✅ `✨ Add X` (emoji replaces the type).
- ❌ Emoji not first: `Add X ✨` → ✅ `✨ Add X`.
- ❌ Multiple emojis: `✨🐛 ...` → pick one, or split into atomic commits.
- ❌ Shortcode in the actual commit: `:sparkles: Add X` → use the rendered emoji `✨` (shortcodes don't render on GitHub).
