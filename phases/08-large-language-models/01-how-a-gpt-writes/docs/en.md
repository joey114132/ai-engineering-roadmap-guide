# How a GPT Writes

> Watch a language model write by scoring every next word, drawing one, and repeating.

**Type:** Build   **Prerequisites:** Python basics, probability   **Time:** ~15 minutes

![Cover illustration for How a GPT Writes](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A language model writes like drawing word cards from a bag. Likelier next words have more copies in the bag. You draw one, write it down, and draw again.

Temperature changes the bag. A low temperature removes copies of unlikely cards, so the same words keep coming back. A high temperature adds copies, so odd words appear and the text drifts.

## Key Terms

- **Token**: a piece of text the model reads and writes, often a word or part of a word.
- **Logit**: the raw score a model gives each possible next token. Higher means likelier.
- **Temperature**: a dial that flattens the next-token probabilities when high and sharpens them when low.
- **Parameter**: one learned number inside the model. Counting them tells you its memory size.

## The Problem

A chat assistant answers one word at a time, and the same question can get different answers. Why does it sometimes repeat itself and sometimes ramble? How big is the thing doing this?

## The Concept

Every GPT answer is one loop, so the loop explains repetition, rambling and size.

[![Words appear one at a time as probability bars are drawn](../assets/clip.gif)](../assets/clip.mp4)

*A sentence grows one word at a time. Each word is drawn from that step's bars.*

![The loop: score, probabilities, draw, append](../assets/diagram-write-loop.png)

*The same five steps repeat for every new token.*

![Parameters by part in GPT-2 small](../assets/diagram-where-params.png)

*The MLPs hold the most numbers, and the token table is the biggest single table.*

![Next-word probabilities at three temperatures](../assets/fig-temperature.png)

*Low temperature piles probability on the likeliest words.*

<details><summary>The math (optional)</summary>

Softmax with temperature `T` turns scores `z` into `p_i = exp(z_i / T) / sum_j exp(z_j / T)`. After "the", cat and dog follow twice and mat and log once, so the scores are ln 2 and 0. At `T = 1` that gives 1/3, 1/3, 1/6, 1/6. At `T = 0.5` the weights are 4, 4, 1, 1, so 0.4, 0.4, 0.1, 0.1.

GPT-2 small has 12 blocks of width 768 and a 50,257-word vocabulary. The token table is 50,257 × 768 = 38,597,376. Each block holds 2,362,368 in attention and 4,722,432 in its MLP. The total is 124,439,808.

</details>

## Build It

Tokens come from greedy longest match, and each step turns counts into probabilities.

```python
def softmax(logits, T=1.0):
    top = max(logits)
    e = [math.exp((z - top) / T) for z in logits]
    return [x / sum(e) for x in e]

def generate(start, n, T=1.0, seed=0):
    rng, words, steps = random.Random(seed), [start], []
    for _ in range(n):
        p = softmax(next_logits(words[-1]), T)
        words.append(rng.choices(VOCAB, p)[0])
        steps.append(p)
    return words, steps
```

`gpt_parts()` adds up the weights and biases of each part.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/08-large-language-models/01-how-a-gpt-writes -q
python3 phases/08-large-language-models/01-how-a-gpt-writes/code/main.py
```

## Use It

Compare `tokenize` with `tiktoken`, and `gpt_params()` with `sum(p.numel() for p in model.parameters())` on the GPT-2 model. Counts differ by library.

Sources: [GPT-2 in Transformers](https://huggingface.co/docs/transformers/model_doc/gpt2), [tiktoken](https://github.com/openai/tiktoken).

## Ship It

`outputs/skill-token-and-size-check.md` estimates tokens and parameters before you pick a model.

## Exercises

1. Call `generate` at temperature 0.1 and 3 and compare the repeats.
2. Add a new sentence to `TEXT` and see which probabilities change.
3. Double `d` in `gpt_parts` and predict the new total before running.
