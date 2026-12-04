---
name: chain-or-graph
description: Use when you design a multi-step model workflow and must decide between a fixed chain and a graph with checks and loops, or when a loop might never end.
---

# Chain or graph

1. List the steps. If each runs once in a fixed order, write a chain and stop.
2. If a later step can show that an earlier one fell short (a missing fact, a failed check, a low score), use a graph: one shared state, one node per step, one edge that reads the state.
3. Give every loop a `max_steps` cap and decide what happens at the cap: return the best answer so far and say it is unfinished.
4. Write the expected path for one example and compare it with the real trace.

Return the chosen shape, the state fields, each edge condition, the cap, and the traced path. Never loop without a cap.
