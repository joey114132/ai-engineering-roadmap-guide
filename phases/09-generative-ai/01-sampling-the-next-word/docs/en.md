# Sampling the Next Word

> Turn next-word probabilities into text, and see why greedy loops and filters keep sampling sane.

**Type:** Build   **Prerequisites:** probability, softmax   **Time:** ~15 minutes

![Cover illustration for Sampling the Next Word](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A model gives each next word a probability, and you decide how to pick. Always taking the top word is like ordering the same dish daily, and it soon loops.

Drawing by chance adds variety, but a rare word can win now and then. So you first cross unlikely words off the menu. Top-k keeps a fixed number of words, and top-p keeps enough to cover most of the probability.

## Key Terms

- **Greedy decoding**: always taking the single most likely next token. It is fast but tends to loop.
- **Temperature**: a dial that flattens the probabilities when high and sharpens them when low.
- **Top-k**: keep only the k likeliest tokens, then draw among them.
- **Top-p**: keep the fewest likeliest tokens whose probabilities add up to p, then draw among them.

## The Problem

A greedy model answers "the" with "the cat the cat the cat". Plain sampling avoids the loop, but now and then it picks a word that makes no sense. How do you keep variety without nonsense?

## The Concept

Decoding is a filter between the probabilities and the draw, and where you cut decides loops or nonsense.

[![Probability bars turn gray from the tail as top-p grows](../assets/clip.gif)](../assets/clip.mp4)

*As p rises, bars are kept from the largest down, and the orange running total shows where the cut falls.*

![Scores, temperature, softmax, cut, draw](../assets/diagram-pipeline.gif)

*Greedy skips the draw, and sampling cuts the tail first.*

![Greedy repeats a pair while sampling varies](../assets/diagram-greedy-vs-sampling.gif)

*The same odds give a loop under greedy and variety under sampling.*

![Words kept by top-p, and repeat share by method](../assets/fig-cutoff-and-repeats.gif)

*Top-p keeps few words when the model is sure, and greedy repeats most.*

<details><summary>The math (optional)</summary>

The eight scores give probabilities 0.405, 0.246, 0.149, 0.090, 0.067, 0.033, 0.007 and 0.003. Their running totals are 0.405, 0.651, 0.800, 0.890 and 0.957 for the top five.

Top-p with p = 0.9 stops at five words, because four reach only 0.890. Kept probabilities are divided by 0.957 so they add up to one again. Top-k with k = 3 always keeps three words.

</details>

## Build It

`top_p` walks from the likeliest word down until the running total reaches `q`, then renormalizes the survivors.

```python
def top_p(p, q):
    keep, total = set(), 0.0
    for i in sorted(range(len(p)), key=lambda i: -p[i]):
        keep.add(i)
        total += p[i]
        if total >= q:
            break
    return renorm([x if i in keep else 0.0 for i, x in enumerate(p)])
```

`generate` applies temperature, the filters, and either the best word or a random draw.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/09-generative-ai/01-sampling-the-next-word -q
python3 phases/09-generative-ai/01-sampling-the-next-word/code/main.py
```

## Use It

Transformers exposes the same dials as `do_sample`, `temperature`, `top_k` and `top_p` in `generate`. Try your values there and compare with the lesson.

Sources: [text generation strategies](https://huggingface.co/docs/transformers/generation_strategies),
[Neural Text Degeneration](https://arxiv.org/abs/1904.09751).

## Ship It

`outputs/skill-sampling-settings.md` picks decoding settings for a task and explains the trade-off.

## Exercises

1. Find the p where top-p keeps exactly four words.
2. Run `generate` with `k=2` and `p=0.5` together and describe the result.
3. Add a word to `LOGITS` and see how many words top-p keeps.
