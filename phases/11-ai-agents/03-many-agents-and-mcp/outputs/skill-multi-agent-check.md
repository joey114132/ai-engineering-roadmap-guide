---
name: multi-agent-check
description: Use when you build or review a writer and critic loop, several cooperating agents, or a tool server that agents call over MCP or JSON-RPC.
---

# Multi-agent and tool-server check

1. Find the loop between agents. It needs a hard round cap in code and a defined result when the cap is hit. Never loop until the agents agree.
2. Check the critic. It should list every broken rule from a written checklist, so a writer can fix them all in one round. A critic that only says "no" cannot be answered.
3. Check the tool server. `tools/list` must give each tool a name, a description and an input schema. A tool that ran and failed returns a result with `isError` true. An unknown method or tool is a protocol error with a standard code.
4. Check handoffs. Each agent should say what it returns and where it writes it, and agents must not edit each other's files.

Return the gaps with the line to change and the round history of one real run. Never raise the round cap to hide agents that cannot agree.
