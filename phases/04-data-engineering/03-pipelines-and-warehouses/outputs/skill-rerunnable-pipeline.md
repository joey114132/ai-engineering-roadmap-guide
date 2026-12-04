---
name: rerunnable-pipeline
description: Use when designing or reviewing a data pipeline, to check that raw data is kept, each step is repeatable and the warehouse is shaped around questions.
---
# Rerunnable pipeline
1. Load the source as is into a raw table tagged with a batch id. Never edit raw rows.
2. Make every step rebuild its output from the step before. Reloading a batch replaces it and a transform deletes and rebuilds its table.
3. Run the whole pipeline twice on the same input and compare row counts and totals. They must match.
4. Count rows at each stage: loaded, rejected, kept. Report the rejected rows and the rule that rejected them.
5. Put measured values in a fact table and names in dimension tables. Check one real question with one join.
6. Compare the SQL transform with a small Python version of the same rule on the same sample.
Return the stage counts, the rerun check and any rule that silently drops rows. Never overwrite the raw table.
