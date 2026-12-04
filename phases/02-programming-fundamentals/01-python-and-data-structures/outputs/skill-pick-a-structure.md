---
name: pick-a-structure
description: Use when a Python job counts, looks up, deduplicates or ranks many items and you must pick between a list, dict, set or heap, or when code slows down as the data grows.
---

# Pick a structure

1. Say the job in one verb: look up by key, check membership, keep in order, count, or keep the best k.
2. Look up by key or count: a dict (or `Counter`). Check membership or remove duplicates: a set. Keep order and scan once: a list.
3. Keep the best or smallest k of a stream: a heap of size k (`heapq`). Do not sort everything when only k are needed.
4. For a bundle of named fields, use a dataclass, frozen if it is a heap key or dict key.
5. If a loop does `x in some_list` inside another loop, turn the list into a set or dict first.

Return the job, the chosen structure, and the step count it saves in Big-O terms. Never replace a structure without a test that the output is unchanged.
