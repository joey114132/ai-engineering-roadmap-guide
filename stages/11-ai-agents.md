# Stage 11: AI agents

An AI agent is a program in which a language model decides what to do next, calls tools, reads the results and repeats until the task is done. This stage covers the agent loop, how tools and memory plug into it, how plans and multiple agents are organized, and how the Model Context Protocol (MCP) standardizes tool access. It builds on the LLMs of stage 08 and the retrieval of stage 10, and stage 12 shows the frameworks that package these patterns.

**Before you start:** Stage 08 (calling an LLM, prompts), stage 10 (retrieval is the most common agent tool), and Python functions, JSON and basic async or threads.
**Rough effort:** 3 to 5 weeks of part-time study (rough estimate).

## Agent architecture

**What it is.** An agent wraps a model in a loop: observe the state, ask the model for the next action, run the action, add the result to the history, and stop when the model gives a final answer or a limit is reached. The model is the decision maker, and everything else (tools, memory, limits, logs) is ordinary code you write.
**Why it matters.** Almost every agent failure, such as endless loops, wrong tool use and runaway cost, is a failure of this surrounding code, not of the model.
**Do this.** Write the loop with a fake model so you can test it offline. Keep a step limit and return how many steps were used.

```python
TOOLS = {"add": lambda a, b: a + b}

def fake_model(history):                      # stand-in for an LLM call
    if history[-1]["role"] == "user":
        return {"tool": "add", "args": {"a": 2, "b": 3}}
    return {"final": f"The answer is {history[-1]['content']}."}

def run(task, max_steps=5):
    history = [{"role": "user", "content": task}]
    for step in range(max_steps):
        action = fake_model(history)
        if "final" in action:
            return action["final"], step
        result = TOOLS[action["tool"]](**action["args"])
        history.append({"role": "tool", "content": str(result)})
    return "stopped: step limit reached", max_steps

print(run("What is 2 + 3?"))
```

**Tick it when** the script prints the answer and a step count, and you can change the fake model to loop forever and watch the step limit stop it.
**Read:** [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) and [A Survey on Large Language Model based Autonomous Agents](https://arxiv.org/abs/2308.11432).

## Tool calling

**What it is.** Tool calling is the mechanism that lets a model request an action. You describe each tool with a name, a plain-language description and a schema for its inputs. The model answers with the tool name and arguments, your code runs it, and you send the result back. The model never runs anything itself.
**Why it matters.** The descriptions and schemas are the only things the model knows about your tools, so their quality sets how often tools are chosen and used correctly.
**Do this.** Generate a tool schema from a Python function's signature and docstring, then dispatch a call that a model would emit.

```python
import inspect
import json

def tool_schema(fn):
    types = {int: "integer", float: "number", str: "string", bool: "boolean"}
    params = inspect.signature(fn).parameters
    return {"name": fn.__name__, "description": inspect.getdoc(fn),
            "input_schema": {"type": "object",
                             "properties": {n: {"type": types[p.annotation]} for n, p in params.items()},
                             "required": [n for n, p in params.items() if p.default is p.empty]}}

def get_weather(city: str, celsius: bool = True):
    """Return the current weather for a city."""
    return f"{city}: 18 C, clear"

REGISTRY = {"get_weather": get_weather}
print(json.dumps(tool_schema(get_weather), indent=1))
call = {"name": "get_weather", "input": {"city": "Seoul"}}   # what a model would emit
print(REGISTRY[call["name"]](**call["input"]))
```

**Tick it when** the schema lists `city` as required and `celsius` as optional, and the dispatch prints the weather line.
**Read:** [Anthropic: tool use](https://docs.anthropic.com/en/docs/build-with-claude/tool-use) and [Toolformer](https://arxiv.org/abs/2302.04761).

## Function calling

**What it is.** Function calling is the same idea as tool calling in the form most provider APIs expose it: you pass function definitions in the request, and the model returns a structured call with JSON arguments that match your schema. Some providers use the name function calling and others say tool use, and the message formats differ in small ways. The important habit is to validate the arguments before you run anything.
**Why it matters.** Structured calls replace fragile text parsing, but a model can still send wrong or missing arguments, so the validation step is yours.
**Do this.** Make one real round trip with a provider API: send a question, receive a tool call, return a result and read the final answer. This example uses the Anthropic Python SDK and takes the model name from an environment variable, so you choose a current one.

```python
import os
import anthropic

client = anthropic.Anthropic()
MODEL = os.environ["ANTHROPIC_MODEL"]
tools = [{"name": "get_weather", "description": "Get the current weather for a city.",
          "input_schema": {"type": "object",
                           "properties": {"city": {"type": "string"}}, "required": ["city"]}}]
messages = [{"role": "user", "content": "What is the weather in Seoul?"}]
resp = client.messages.create(model=MODEL, max_tokens=300, tools=tools, messages=messages)
call = next(b for b in resp.content if b.type == "tool_use")
print(call.name, call.input)
messages += [{"role": "assistant", "content": resp.content},
             {"role": "user", "content": [{"type": "tool_result", "tool_use_id": call.id,
                                           "content": "18 C, clear"}]}]
final = client.messages.create(model=MODEL, max_tokens=300, tools=tools, messages=messages)
print(final.content[0].text)
```

**Tick it when** the script prints a tool call with `city` set and then a sentence that uses your fake weather result.
**Read:** [OpenAI function calling guide](https://platform.openai.com/docs/guides/function-calling) and [JSON Schema: understanding JSON Schema](https://json-schema.org/understanding-json-schema).

## Agent memory

**What it is.** Agent memory has two parts. Short-term memory is the message history inside the context window. Long-term memory is stored outside the model, such as in a file or a vector index, and the agent reads from it when needed. Because the window is limited, older turns are often summarized or dropped.
**Why it matters.** Without long-term memory an agent forgets the user's preferences between sessions, and without trimming short-term memory the context fills with stale detail.
**Do this.** Build a small memory that saves facts to a JSON file and recalls them by word overlap in a new session. Then find a paraphrase it misses, which is the case where embeddings help.

```python
import json, os, tempfile, time

class Memory:
    def __init__(self, path):
        self.path = path
        self.items = json.load(open(path)) if os.path.exists(path) else []

    def add(self, text):
        self.items.append({"t": time.time(), "text": text})
        json.dump(self.items, open(self.path, "w"))

    def recall(self, query, k=2):
        q = set(query.lower().split())
        scored = [(len(q & set(i["text"].lower().split())), i["t"], i["text"]) for i in self.items]
        return [text for hits, _, text in sorted(scored, reverse=True)[:k] if hits > 0]

path = os.path.join(tempfile.mkdtemp(), "mem.json")
m = Memory(path)
for fact in ["user prefers Python over Java", "user robot runs ROS 2", "meeting on Friday"]:
    m.add(fact)
print(Memory(path).recall("user prefers"))          # a fresh object, as in a new session
print(Memory(path).recall("favorite programming language"))
```

**Tick it when** the first query lists the Python fact first, from the saved file, the second returns an empty list, and you can say which stage 07 tool would fix that.
**Read:** [MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560) and [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442).

## Planning & reasoning

**What it is.** For tasks with many steps, an agent can write a plan first and then execute it, instead of deciding one step at a time. Plans work best when steps declare their dependencies, so the code can order them and retry a failed step. Reasoning methods such as chain of thought, tree of thoughts and reflection let the model think before it acts or review its own result.
**Why it matters.** A plan makes long tasks inspectable and restartable. You can see what was intended, which step failed, and where to resume.
**Do this.** Represent a plan as a dependency graph, run it in a valid order with the standard library, and add one retry for a step that fails the first time.

```python
from graphlib import TopologicalSorter

plan = {"fetch_data": set(), "clean": {"fetch_data"}, "train": {"clean"},
        "report": {"train", "clean"}}

def run_step(name, attempt):
    if name == "train" and attempt == 0:
        raise RuntimeError("out of memory")
    return f"{name} ok"

for name in TopologicalSorter(plan).static_order():
    for attempt in range(2):
        try:
            print(run_step(name, attempt))
            break
        except RuntimeError as e:
            print(f"{name} failed ({e}), retrying")
    else:
        print("giving up on", name)
        break
```

**Tick it when** `train` fails once, succeeds on the retry, and `report` runs last, and you can describe what a model would have to output to produce this plan.
**Read:** [Tree of Thoughts](https://arxiv.org/abs/2305.10601) and [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366).

## Multi-agent systems

**What it is.** A multi-agent system splits work between several agents with different instructions or tools. Common shapes are an orchestrator that hands tasks to workers, and a writer that is checked by a separate critic. The main benefits are parallel work and a fresh reviewer that did not write the draft.
**Why it matters.** More agents also mean more cost and more ways to fail, so you should add one only when it earns its place, for example for independent subtasks or a bulky search whose details you do not need afterward.
**Do this.** Build an orchestrator that runs three workers in parallel and a critic loop capped at three rounds. The workers are plain functions here, so you can see the control flow before adding models.

```python
from concurrent.futures import ThreadPoolExecutor

def worker(topic):
    return f"notes on {topic}"

def writer(notes, feedback=""):
    return " | ".join(notes) + (f" [revised: {feedback}]" if feedback else "")

def critic(draft):
    return "PASS" if "revised" in draft else "add a conclusion"

with ThreadPoolExecutor(3) as pool:
    notes = list(pool.map(worker, ["sensors", "planning", "control"]))
draft = writer(notes)
for round_no in range(1, 4):
    verdict = critic(draft)
    if verdict == "PASS":
        break
    draft = writer(notes, verdict)
print(round_no, draft)
```

**Tick it when** the script finishes in round 2 and you can explain why the loop has a hard cap of three rounds.
**Read:** [AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation](https://arxiv.org/abs/2308.08155).

## MCP

**What it is.** The Model Context Protocol (MCP) is an open standard for connecting AI applications to tools and data. An MCP server exposes tools, resources and prompts. An MCP client, built into an app such as an IDE or chat assistant, discovers them and lets the model call them. One server then works with any client that speaks the protocol.
**Why it matters.** You write a tool once instead of once per framework, and you can reuse servers other people have published.
**Do this.** Write an MCP server with one tool using the official Python SDK, and test it with the inspector. The class name has changed between SDK releases (older ones call it `FastMCP`), so check the README of the version you install.

```python
# server.py   (install with: pip install "mcp[cli]")
from mcp.server import MCPServer

mcp = MCPServer("Demo")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b
# run the inspector from the same folder with: mcp dev server.py
```

**Tick it when** the inspector lists the `add` tool, calling it with 1 and 2 returns 3, and you can say which side (client or server) runs the code.
**Read:** [Model Context Protocol](https://modelcontextprotocol.io/) and the [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk).

## Agent orchestration

**What it is.** Orchestration is the code that decides which step runs next, how state is passed along, and when to stop or ask a person. A graph is a natural fit: nodes are steps, edges are transitions, and conditional edges choose a branch based on the state. Frameworks such as LangGraph provide this with state handling and limits built in.
**Why it matters.** Explicit control flow with step limits is what makes an agent debuggable and safe to leave running.
**Do this.** Build a two-node loop in LangGraph that repeats a step until a counter reaches 3, with a recursion limit as a safety stop.

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    n: int
    log: list[str]

def work(state: State):
    return {"n": state["n"] + 1, "log": state["log"] + [f"step {state['n']}"]}

def route(state: State):
    return "work" if state["n"] < 3 else END

g = StateGraph(State)
g.add_node("work", work)
g.add_edge(START, "work")
g.add_conditional_edges("work", route)
app = g.compile()
print(app.invoke({"n": 0, "log": []}, {"recursion_limit": 10}))
```

**Tick it when** the printed log shows steps 0 to 2 and `n` equal to 3, and you can set the limit to 2 and see the error it raises.
**Read:** [LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview) and [LangGraph on GitHub Pages](https://langchain-ai.github.io/langgraph/).

## Stage project

Build a research assistant agent that answers questions about your own documents and a calculator. One to two days.

1. Reuse your retrieval code from stage 10 as a `search_docs(query)` tool, and add a `calculate(expression)` tool that only accepts numbers and basic operators.
2. Write the agent loop with tool schemas generated from the functions, argument validation, a step limit, and a log of every step to a JSONL file.
3. Add the memory class so the agent saves one user preference and recalls it in a new run.
4. Expose `search_docs` through an MCP server and call it from the inspector.
5. Write 10 test tasks (some need a tool, some do not, one is impossible) and report how many the agent solves, how many steps each used, and how it handles the impossible one.

**Done when** the script solves at least 7 of 10 tasks, the log lets you replay each run step by step, and the impossible task ends with a clear message and not a loop.
