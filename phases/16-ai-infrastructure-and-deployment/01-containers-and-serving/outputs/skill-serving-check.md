---
name: serving-check
description: Use when a model service gets slow under load, when sizing replicas or batching for an endpoint, or when a deploy sends traffic to copies that are still loading.
---

# Serving check

1. Measure one call: its fixed cost and its cost per extra request. Without those two numbers, any batch size is a guess.
2. Compute capacity one by one and per batch size, then compare it with the arrival rate. If arrivals are higher, the line grows without end.
3. Check batching: the batch size cap and the wait cap, and the worst delay a lone request can see.
4. Check replicas: how many run, whether each loads the model before taking traffic, and whether a readiness check gates it.
5. Report p50 and p95 latency from a load test, not only the average.

Return capacity against arrivals, the batch and wait settings, and the replica count with its readiness check. Never raise limits to hide a queue; say which lever is cheapest.
