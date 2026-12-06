# Prompts and Context Windows

> Test a prompt like an experiment, and see what a full context window throws away.

**Type:** Build   **Prerequisites:** Python basics   **Time:** ~15 minutes

![Cover illustration for Prompts and Context Windows](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A model only works from the page you hand it. Two wordings of one request can give different results, so you try each on a few cases and keep the best scorer.

The page has a fixed size, like a desk that holds only so many sheets. When a new sheet arrives on a full desk, the oldest sheet goes in the bin. Anything only that sheet said is gone.

## Key Terms

- **Prompt**: the text you give a model, with instructions, examples and the question.
- **Evaluation**: running a prompt on cases with known answers and counting how many it gets right.
- **Context window**: the most text a model can read and write in one request, prompt and reply together.
- **Trimming**: dropping the oldest messages so a chat fits the window while keeping the system message.

## The Problem

You reword a prompt and the answers look better, but you tried one question. In a long chat the assistant suddenly forgets your order number. What makes a prompt change real, and where did the number go?

## The Concept

A prompt change counts only if a test says so, and text outside the window is invisible.

[![Chat messages arrive and the oldest are dropped from the window](../assets/clip.gif)](../assets/clip.mp4)

*Messages arrive, the oldest turn gray, and the order number is lost until it is pinned.*

![Testing a prompt: answer, count matches, keep the best](../assets/diagram-prompt-test-loop.gif)

*Change one thing, run the same cases, keep the highest score.*

![System, old and new messages competing for the window](../assets/diagram-window.gif)

*The system message stays and the oldest messages go first.*

![Prompt scores and messages kept at each budget](../assets/fig-prompt-scores-and-budget.gif)

*Only one wording passes, and the old fact returns only at the largest budget.*

<details><summary>The math (optional)</summary>

A prompt's score is hits divided by cases: bare and polite get 0 of 3, strict gets 3 of 3. The chat has 3 words of system message, 6 in the order message, ten filler messages of 7 and a question of 6. Together that is 85 words.

At a budget of 40 the window keeps the system message (3), four fillers (28) and the question (6): 37 words. The order message is dropped. It fits only from a budget of 85.

</details>

## Build It

`score` runs every case. `fit` keeps the system message, then walks back from the newest message while the budget allows.

```python
def score(template):
    return sum(call_model(template.format(text=t)).strip() == want for t, want in CASES)

def fit(messages, budget):
    system, rest = messages[0], messages[1:]
    used, kept = count(system["content"]), []
    for msg in reversed(rest):
        n = count(msg["content"])
        if used + n > budget:
            break
        kept.append(msg)
        used += n
    return [system] + kept[::-1], used
```

`pin` copies a fact into the system message, which `fit` never drops.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/08-large-language-models/02-prompts-and-context-windows -q
python3 phases/08-large-language-models/02-prompts-and-context-windows/code/main.py
```

## Use It

Swap `call_model` for a real API call and `count` for the provider's token counter. Compare scores per prompt, then check which facts survive trimming.

Sources: [Anthropic prompt engineering](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview),
[context windows](https://docs.anthropic.com/en/docs/build-with-claude/context-windows),
[Lost in the Middle](https://arxiv.org/abs/2307.03172).

## Ship It

`outputs/skill-prompt-and-window-check.md` tests a prompt on cases and checks what a window drops.

## Exercises

1. Add a fourth prompt and a fourth case, then rerun `best_prompt`.
2. Find the smallest budget where the question and the order message both fit.
3. Change `fit` to keep the first user message too, and say what it costs.
