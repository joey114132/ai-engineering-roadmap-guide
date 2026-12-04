---
name: tune-vector-search
description: Use when a vector search is too slow, when you choose how many lists or clusters an index should probe, or when someone asks how much accuracy an approximate index loses.
---

# Tune vector search

1. Take 50 to 100 real queries. For each, get the exact top-k by brute force. That is the truth.
2. Run the index at several probe counts. For each, record mean recall at k and mean distance checks per query.
3. Choose the smallest probe count whose recall meets the product's target. Say the target and the measured value.
4. Compare its distance checks with brute force. If the saving is small, a plain scan may be the better choice.

Return the recall, distance checks and probe count in a small table. Never report recall measured against the index's own answers.
