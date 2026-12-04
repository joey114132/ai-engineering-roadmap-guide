---
name: coding-assistant-check
description: Use when building or reviewing an LLM coding loop that edits files and runs tests: sandbox folder, fixed test command, timeout and attempt cap.
---

# Coding assistant check

1. Confirm the model works on a copy of the task folder. List every tool it can call and what each can touch.
2. Resolve every path and refuse any that leaves the folder. Test with `../x` and an absolute path.
3. Run tests with one fixed command chosen by the app, with a timeout. Test with a patch that hangs.
4. Cap the attempts and stop at the first pass. Report pass@1 and pass@3 over several tasks.
5. Rerun after each patch without stale caches, for example `python -B`.

Return the sandbox test results, the timeout test and the pass rates. Never let the model pick the command.
