---
name: recommender-baseline-check
description: Use when building or reviewing a recommender: hold-out evaluation, a popularity baseline, hit rate at k and filtering of items the user has already seen.
---

# Recommender baseline check

1. Hide one liked item per user. Confirm the model trains without it.
2. Build the popularity baseline and measure hit rate at k on the same hidden items.
3. Measure every other model the same way, at more than one k. Report the number of users, since a gap near the standard error is noise.
4. Confirm no recommended item is one the user already liked, and that a user with no history gets a sane fallback.
5. Ship only a model that beats popularity by a clear margin on several seeds.

Return a table of hit rates per method and k, the user count, and which models were dropped. Never report a model that has no popularity row beside it.
