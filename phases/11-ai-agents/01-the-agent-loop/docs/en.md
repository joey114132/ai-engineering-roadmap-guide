# The Agent Loop

> Build the loop that lets a model call tools, read the results, and stop on its own or at a limit.

**Type:** Build   **Prerequisites:** Python functions   **Time:** ~15 minutes

![Cover illustration for The Agent Loop](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

An agent is a language model that can ask for help. Picture a student with a calculator: the student presses keys, reads the display, then presses more keys or writes the answer. That cycle repeats until the student says done.

A teacher also caps the number of tries, so a stuck student cannot press keys forever.

## Key Terms

- **Agent**: a program that lets a model choose an action, see its result, and repeat until it can answer.
- **Tool**: a function the agent may call, such as a weather lookup. The model asks for it by name and arguments.
- **Schema**: a typed description of a tool's name and arguments, shown to the model so it asks correctly.
- **Step limit**: a hard cap on how many times the loop may run before the program stops it.

## The Problem

A user asks which of two cities is warmer. A model alone cannot know today's weather, so it must ask a tool, read the reply, and ask again for the second city. Who decides what happens after each result, and when does it stop?

## The Concept

An agent is a model inside a loop that runs its tool requests and feeds the results back.

[![The loop runs two tool calls and then answers](../assets/clip.gif)](../assets/clip.mp4)

*Two tool calls fill the log, and step three gives the answer.*

![The agent loop](../assets/diagram-agent-loop.png)

*Each tool result goes back to the model.*

![From a function to a tool schema](../assets/diagram-tool-schema.png)

*The schema comes from the function itself.*

![A normal run and a run that never stops](../assets/fig-runs.png)

*The step limit ends the second run after four calls.*

<details><summary>The math (optional)</summary>

The scripted model makes two tool calls and then answers, which is 3 steps. The stuck model asks for Oslo every time, so a limit of 4 stops it after 4 calls.

A parameter is required when it has no default value. For `weather`, only `city` is required. Types map as str to string, int to integer, float to number and bool to boolean.

The check uses `type(v) is want`, so `True` is rejected for an integer even though Python treats it as 1. The weather table holds Oslo at 3 C and Rome at 14 C. Fahrenheit is 3 × 9 / 5 + 32 = 37.4 F.

</details>

## Build It

`schema` reads a function's signature. `call` checks a request against it and returns an error as plain text, so the model can read it and try again.

```python
def schema(fn):
    ps = inspect.signature(fn).parameters
    return {"name": fn.__name__, "description": inspect.getdoc(fn),
            "parameters": {"type": "object", "properties": {n: {"type": JSON_TYPE[p.annotation]} for n, p in ps.items()},
                           "required": [n for n, p in ps.items() if p.default is p.empty]}}
```

`run` asks the model, calls the tool, appends the result, and repeats. It returns when the model gives a final answer or the step limit is hit.

```python
def run(task, model, max_steps=6, log=None):
    messages = [{"role": "user", "content": task}]
    for step in range(1, max_steps + 1):
        out = model(messages)
        if "final" in out:
            return {"answer": out["final"], "steps": step, "stopped": False}
        obs = call(out["tool"], out["args"])
        messages += [{"role": "assistant", "content": json.dumps(out)}, {"role": "tool", "content": obs}]
    return {"answer": "stopped: step limit reached", "steps": max_steps, "stopped": True}
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/11-ai-agents/01-the-agent-loop -q
python3 phases/11-ai-agents/01-the-agent-loop/code/main.py
```

## Use It

Hosted model APIs take a schema like ours and reply with a tool name and arguments. Your code still runs the tool and sends the result back. Swap `scripted_model` for a real API call and keep the loop.

Sources: [Anthropic tool use](https://docs.anthropic.com/en/docs/build-with-claude/tool-use), [OpenAI function calling](https://platform.openai.com/docs/guides/function-calling), [ReAct](https://arxiv.org/abs/2210.03629).

## Ship It

`outputs/skill-agent-loop-check.md` reviews an agent loop for a step limit, argument checks and a replayable log.

## Exercises

1. Add a tool `multiply` and read its generated schema.
2. Call `weather` with `city=5` and read the error.
3. Set `max_steps` to 2 for the scripted model and say what happens.
