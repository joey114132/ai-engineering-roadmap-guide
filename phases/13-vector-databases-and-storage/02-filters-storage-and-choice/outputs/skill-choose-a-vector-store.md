---
name: choose-a-vector-store
description: Use when a vector search needs metadata filters, when results come back fewer than requested, when vector memory is too big, or when you must pick where vectors should live.
---

# Choose a vector store

1. Ask for k results with the real filter on. If fewer than k come back while enough items pass the filter, the filter runs after the search. Move it before, or into the search.
2. Measure selectivity: the share of items a typical filter keeps. Strict filters need pre-filtering or an engine that filters during search.
3. Size the memory: items x numbers per vector x bytes per number. Try int8 and measure recall against float32 on real queries before accepting it.
4. Place the vectors: already in PostgreSQL and moderate size, add a vector column. No servers wanted, a managed service. Keyword plus vector, an engine with hybrid search.

Return the filter order, the selectivity, the memory in GB for each storage type, the measured recall, and the placement with one reason.
