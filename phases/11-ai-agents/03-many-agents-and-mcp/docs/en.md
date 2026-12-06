# Many Agents and MCP

> Let two agents check each other's work within a hard round cap, and let tools live behind a standard server.

**Type:** Build   **Prerequisites:** Memory and Planning   **Time:** ~15 minutes

![Cover illustration for Many Agents and MCP](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

Picture an editor and a writer. The writer hands in a draft, the editor lists what is wrong, and the writer fixes it. The editor says yes, or the deadline arrives and the work stops.

Tools are a shared toolbox in the hall. Any worker can ask what is inside and borrow one, using the same words every time.

## Key Terms

- **Multi-agent system**: several agents, each with its own job, that pass work to one another.
- **Critic**: an agent that checks a draft against written rules and lists every broken rule.
- **Round cap**: a hard limit on how many times the writer and critic may go back and forth.
- **MCP**: Model Context Protocol, a standard way for an agent to list and call tools on a server.
- **JSON-RPC**: the message format MCP uses. Each request has a method name and an id, and each reply carries that id.

## The Problem

One agent that writes and judges its own work tends to approve itself. A second agent with a fixed checklist catches more. But two agents can argue forever, and every team wires its tools differently.

## The Concept

A capped writer and critic loop gives a second opinion, and an MCP server gives every agent one way to find and call tools.

[![Two writers meet a critic, one passes and one hits the cap](../assets/clip.gif)](../assets/clip.mp4)

*The scripted writer is accepted in round two. The stubborn one is stopped at round three.*

![Writer and critic](../assets/diagram-writer-critic.gif)

*The critic sends feedback back to the writer.*

![An agent talks to an MCP server](../assets/diagram-mcp.gif)

*The agent lists tools first, then calls one.*

![Problems per round and three kinds of reply](../assets/fig-rounds-and-replies.gif)

*A failed tool is a result. An unknown tool is a protocol error.*

<details><summary>The math (optional)</summary>

The task needs a note of at most 8 words that names the Moon. The first draft has 12 words and no Moon, so the critic reports 2 problems.

Round two uses the `find_fact` tool, which returns "Tides follow the Moon's pull". That is 5 words and has the Moon, so the critic reports 0 problems.

The stubborn writer repeats its first draft, so it has 2 problems in all 3 rounds and the cap stops it.

JSON-RPC error codes: -32601 means the method was not found and -32602 means invalid parameters, which MCP uses for an unknown tool.

</details>

## Build It

`handle` takes one JSON-RPC request and returns one reply. A tool that runs and fails returns a normal result with `isError` set, so the model can read what went wrong.

```python
def handle(req):
    base = {"jsonrpc": "2.0", "id": req.get("id")}
    if req.get("method") == "tools/list":
        return {**base, "result": {"tools": tools}}
    ...  # tools/call: unknown tool -> error -32602, tool failure -> isError True
```

`refine` runs the writer and critic with a hard cap. It returns the history so you can see every round.

```python
for rnd in range(1, max_rounds + 1):
    draft = writer(task, problems)
    problems = critic(draft)
    if not problems:
        return {"accepted": True, "rounds": rnd, "history": history}
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/11-ai-agents/03-many-agents-and-mcp -q
python3 phases/11-ai-agents/03-many-agents-and-mcp/code/main.py
```

## Use It

The MCP specification defines `tools/list` and `tools/call` with this shape, so a compatible agent can use any server that follows it.

Sources: [MCP tools specification](https://modelcontextprotocol.io/specification/latest/server/tools), [JSON-RPC 2.0](https://www.jsonrpc.org/specification), [Model Context Protocol](https://modelcontextprotocol.io).

## Ship It

`outputs/skill-multi-agent-check.md` reviews a writer and critic setup and a tool server for round caps, error handling and clear tool descriptions.

## Exercises

1. Add a third rule to `critic`, such as no commas, and watch the rounds change.
2. Call `tools/call` with `count_words` and no arguments and say which kind of reply you get.
3. Set `max_rounds` to 1 for the scripted writer and say what the history shows.
