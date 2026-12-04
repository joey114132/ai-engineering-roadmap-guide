---
name: agent-loop-check
description: Use when you write or review an agent loop that lets a model call tools, or when an agent runs too long, repeats itself or crashes on a bad tool call.
---

# Agent loop check

1. Find the loop. It must have a hard step limit set in code, not in the prompt, and a clear return value when the limit is hit.
2. Check every tool. Its schema should come from the function, mark required arguments, and reject missing or wrongly typed arguments.
3. Confirm that a bad call returns error text to the model instead of raising, so the model can correct itself.
4. Confirm each step writes one log line with the step number, tool, arguments and result, so a run can be replayed.

Return what is missing, with the line to change. Never raise the step limit to make a failing run pass.
