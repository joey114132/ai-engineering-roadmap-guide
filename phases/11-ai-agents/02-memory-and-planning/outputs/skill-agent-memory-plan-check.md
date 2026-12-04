---
name: agent-memory-plan-check
description: Use when an agent forgets facts from earlier, recalls irrelevant ones, runs steps in the wrong order, or stops the whole job because one step failed.
---

# Agent memory and plan check

1. Find where facts are saved. Recall should score by relevance first and recency second, and a fact with no overlap with the question should score zero.
2. Check short-term memory. The window must drop the oldest messages first and say how many words or tokens it keeps.
3. List the plan as steps with the steps each one needs. Run order must come from those needs, not from list order.
4. Check failures. A failing step needs a retry limit, and the steps that depend on it must be skipped, not run on missing input. Independent steps should still run.

Return the gaps with the line to change, and the trace of one run with a forced failure. Never raise the retry limit to hide a step that always fails.
