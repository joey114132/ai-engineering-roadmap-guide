---
name: safe-git-workflow
description: Use before committing, pushing or rewriting history, and when you must find which commit broke a model, a data file or a script.
---

# Safe git workflow

1. Look before you save: `git status` and `git diff`. Stage files by name, not with a blanket add, so data dumps, secrets and local settings stay out.
2. Commit small, with a message that says why. One logical change per commit makes a bad one easy to find.
3. To find a break, use `git log --oneline` and `git bisect` between a good and a bad commit.
4. Never rewrite commits that others already have. Rewriting one changes every later id, which is how git protects history.
5. Chain read-only shell tools to inspect logs: `grep`, `sort`, `uniq -c`, `head`. Check the input with `head` before a long pipe.

Return the files you staged, the commit message, and the commit that introduced a problem. Never run a force push or a hard reset without the owner's approval.
