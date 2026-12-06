# Chains and Graphs

> Wire model steps into a fixed line, then add a loop that checks its own answer.

**Type:** Build   **Prerequisites:** Phase 11, the agent loop   **Time:** ~15 minutes

![Cover illustration for Chains and Graphs](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A chain of steps is like a cafeteria line. Every tray visits the same stations in the same order.

A graph is like a cook who tastes the soup and goes back to the pot when it needs salt. The line never looks back, but the cook picks the next step from what the tasting found, so the work repeats only while something is missing.

## Key Terms

- **Chain**: steps that always run in the same order, each one passing its result to the next.
- **State**: the shared notes of one run, such as the question, the answer so far and what is still missing.
- **Node**: one step in a graph. It reads the state and returns an updated copy.
- **Edge**: the link that says which node runs next. It can be fixed or chosen from the state.
- **Chunk**: one small piece of a document, here a sentence, that a search can find.

## The Problem

An answer must mention three facts, but the first search finds only one sentence. A chain runs once and hands back that thin answer. How does the program notice the gap and fetch the rest?

## The Concept

Real AI products need steps that check their own work, so libraries let you draw the steps as a chain or as a graph.

[![The graph visiting draft, check and revise until all three keys are covered](../assets/clip.gif)](../assets/clip.mp4)

*The graph runs six steps and the answer grows from none to three keys.*

![A chain runs three boxes once](../assets/diagram-chain.gif)

*A chain has no way back.*

![A graph loops from check to revise and back](../assets/diagram-graph.gif)

*The check chooses between revising and finishing.*

![Keys covered after each step, chain against graph](../assets/fig-keys-covered.gif)

*The chain stops at one key. The graph keeps going to three.*

<details><summary>The math (optional)</summary>

A chain is function composition: `(f | g)(x) = g(f(x))`. A graph is a loop. Run the node, store the new state, then follow its edge to the next node until the edge says END.

Here the first search covers 1 of 3 keys. Each revise adds one sentence, so two revises are needed. The path is draft, check, revise, check, revise, check, which is 6 steps. A `max_steps` cap stops a loop that never passes.

</details>

## Build It

A step pipes into the next one, and a search picks the sentence sharing the most words with the question.

```python
class Step:
    def __init__(self, fn): self.fn = fn
    def __call__(self, x): return self.fn(x)
    def __or__(self, other): return Step(lambda x: other(self(x)))

def retrieve(sents, question):
    return max(sents, key=lambda s: len(words(s) & words(question)))
```

The graph runner calls a node, saves the state, and asks the edge where to go.

```python
while node != "END":
    state = nodes[node](state)
    trace.append((node, state))
    node = edges[node](state) if callable(edges[node]) else edges[node]
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/12-ai-frameworks-and-libraries/01-chains-and-graphs -q
python3 phases/12-ai-frameworks-and-libraries/01-chains-and-graphs/code/main.py
```

## Use It

LangChain supplies the chain parts and a common model interface. LangGraph is a low-level framework for stateful agents: nodes, edges and a shared state like `run_graph`. LlamaIndex builds the chunk index for you. Compare each with this lesson's version.

Sources: [LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview),
[LangChain introduction](https://python.langchain.com/docs/introduction/),
[LlamaIndex documentation](https://docs.llamaindex.ai/en/stable/).

## Ship It

`outputs/skill-chain-or-graph.md` decides whether a task needs a graph and checks that every loop has a cap.

## Exercises

1. Add a fourth key to `KEYS` and a sentence for it, then predict the step count.
2. Set `max_steps=4` in the lesson run and say what happens.
3. Make `check` pass when two of three keys are covered and compare the path.
