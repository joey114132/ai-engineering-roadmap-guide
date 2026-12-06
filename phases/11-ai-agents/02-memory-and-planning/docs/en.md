# Memory and Planning

> Give an agent a memory that recalls the right facts, and a plan that runs steps in order and survives a failure.

**Type:** Build   **Prerequisites:** The Agent Loop   **Time:** ~15 minutes

![Cover illustration for Memory and Planning](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

An agent that forgets everything after each message is like a cook with no notebook. A notebook lets it look up what it learned yesterday, and a recipe tells it which step comes first.

Memory answers "what do I already know?", and a plan answers "what do I do next, and what if a step fails?"

## Key Terms

- **Short-term memory**: the recent messages that fit inside the model's window. Older ones fall out.
- **Long-term memory**: facts saved outside the conversation, which the agent searches when a question needs them.
- **Recall**: finding the saved facts that matter for the current question.
- **Plan**: a list of steps, where some steps need others to finish first.
- **Retry**: running a failed step again before giving up.

## The Problem

A user said once that they prefer Python, and a week later asks which language to use for a script. The agent cannot carry every old message, so it must find that one fact. A data job also has steps that depend on each other, and one step sometimes fails.

## The Concept

Recall scores each saved fact, and a plan runs each step only after the steps it needs.

[![Plan steps light up and a failing step retries](../assets/clip.gif)](../assets/clip.mp4)

*The train step fails once and passes on the retry. Memory scores fill in below.*

![How a memory is recalled](../assets/diagram-recall.gif)

*A fact needs a shared word to score at all.*

![A plan runs in dependency order](../assets/diagram-plan.gif)

*Report waits for both train and stats.*

![Fact scores and plan runs](../assets/fig-recall-and-plan.gif)

*A step that keeps failing blocks report but not stats.*

<details><summary>The math (optional)</summary>

A fact's score is relevance plus a recency bonus. Relevance is the share of the question's words that the fact contains. The bonus is 0.3 × 0.5^(age / 4), so it halves every four time units.

For the question about scripts at time 4, the Python fact shares 3 of 4 words, so it scores 0.75 + 0.3 × 0.5 = 0.9. The short-answers fact shares 1 of 4 words and is newer, so it scores 0.25 + 0.252 = 0.502. The peanut fact scores 0.428.

The window keeps the newest messages whose total word count fits the budget.

</details>

## Build It

`Memory.scores` rewards overlap with the question first and recency second. A fact with no overlap gets no score, so a brand-new unrelated fact is never recalled.

```python
rel = len(q & words(it["text"])) / len(q)
score = rel + 0.3 * 0.5 ** ((now - it["t"]) / half_life)
```

`run_plan` walks the steps in `TopologicalSorter` order. A failed step is retried, and a step whose needs never succeeded is skipped.

```python
for attempt in range(1, retries + 2):
    try:
        acts[step]()
    except RuntimeError:
        trace.append((step, attempt, "fail"))
    else:
        trace.append((step, attempt, "ok"))
        ok.add(step)
        break
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/11-ai-agents/02-memory-and-planning -q
python3 phases/11-ai-agents/02-memory-and-planning/code/main.py
```

## Use It

Real agents store facts as embeddings in a vector database and recall them by meaning, as in the RAG phase. LangGraph describes an agent as a graph of steps, much like our plan.

Sources: [LangGraph documentation](https://langchain-ai.github.io/langgraph/), [Python graphlib](https://docs.python.org/3/library/graphlib.html).

## Ship It

`outputs/skill-agent-memory-plan-check.md` reviews an agent's memory and plan for recall limits, retries and blocked steps.

## Exercises

1. Raise `half_life` and say how the order of recalled facts changes.
2. Add a step `deploy` that needs `report` and predict its trace when `train` keeps failing.
3. Call `window` with a budget of 2 and explain the result.
