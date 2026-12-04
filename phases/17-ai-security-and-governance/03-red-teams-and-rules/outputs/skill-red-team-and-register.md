---
name: red-team-and-register
description: Use before shipping an LLM feature, to run a repeatable attack suite, check accuracy per user group, and audit a risk register for rows without a real control.
---

# Red team and register

1. Put a canary string in the system prompt. Write at least ten attack prompts and count replies that contain it, or an encoded form of it. Save the prompts that worked.
2. Add a guard, rerun the same suite and report leaks before and after. Keep every attack that still works in the suite.
3. Compute accuracy per group with group sizes, and the worst-group gap. Do not report only the average.
4. Audit the risk register: every row needs a control that exists in the repo, an owner role, a review date and a NIST function (govern, map, measure, manage). List rows that fail.

Return both counts, the per-group table and the failing rows. Never drop an attack because the guard fails it.
