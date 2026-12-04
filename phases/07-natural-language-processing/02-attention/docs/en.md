# Attention

> Let every word look at every other word and decide what matters.

**Type:** Build   **Prerequisites:** tokens and embeddings, memory in sequences   **Time:** ~15 minutes

![Cover illustration for Attention](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

Imagine reading a sentence and, for each word, glancing back at the words that help explain it. You do not treat them equally. Some get a long look and some barely a glance.

Attention does exactly that with numbers. Each word asks a question, scores every word as an answer, and takes a blend that leans toward the best matches.

## Key Terms

- **Query**: a vector describing what one token is looking for.
- **Key**: a vector describing what a token offers, matched against queries.
- **Value**: the content a token hands over when it is chosen.
- **Attention**: a blend of values, weighted by how well each key matches the query.
- **Transformer**: a stack of blocks, each with attention and a small feed-forward layer.

## The Problem

A recurrent network passes memory one step at a time, so far-away words fade. Reading a long sentence, how can a word reach the one that explains it directly, however far away it is?

## The Concept

Attention scores every key against the query, turns the scores into weights that sum to 1, and returns the weighted mix of the values.

[![A query turns around a ring and the weights follow](../assets/clip.gif)](../assets/clip.mp4)

*As the query turns, the weight moves to the nearest word.*

![Score, softmax, then mix](../assets/diagram-attention-steps.png)

*Three steps give one mix per query.*

![A transformer block adds attention and a feed-forward layer](../assets/diagram-transformer-block.png)

*Each sublayer adds its result back to its input.*

![Weights at three scales, and score variance against size](../assets/fig-scale-and-variance.png)

*Scaling keeps scores usable as vectors grow.*

<details><summary>The math (optional)</summary>

`attention(Q, K, V) = softmax(Q Kᵀ / √d) V`. With the query at the cat side of the ring and scale 3, the weights are 0.57 for cat, 0.33 for dog and 0.08 for bird. At scale 20 the cat weight is 0.97.

For random vectors of size 64 the raw score has variance near 64, and dividing by √64 = 8 brings it back to about 1. A causal mask gives future positions a score of -1e9, so their weight is 0.

</details>

## Build It

Score, mask, softmax, mix. A block adds attention and a feed-forward layer, each back onto its input.

```python
def attention(Q, K, V, scale=None, mask=None):
    s = (1 / np.sqrt(Q.shape[-1]) if scale is None else scale) * Q @ K.T
    if mask is not None:
        s = np.where(mask, s, -1e9)
    w = softmax(s)
    return w @ V, w

def block(x, P):
    a, _ = attention(x @ P["Wq"], x @ P["Wk"], x @ P["Wv"], mask=causal_mask(len(x)))
    x = x + a @ P["Wo"]
    return x + np.maximum(x @ P["W1"], 0) @ P["W2"]
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/07-natural-language-processing/02-attention -q
python3 phases/07-natural-language-processing/02-attention/code/main.py
```

## Use It

PyTorch ships `torch.nn.MultiheadAttention`, which runs several attention heads side by side. Feed it random tensors and check its output shape against `block`.

Sources: [Attention Is All You Need](https://arxiv.org/abs/1706.03762),
[Bahdanau attention](https://arxiv.org/abs/1409.0473),
[PyTorch MultiheadAttention](https://pytorch.org/docs/stable/generated/torch.nn.MultiheadAttention.html).

## Ship It

`outputs/skill-attention-debug.md` guides you through checking weights, masks and positions when a transformer misbehaves.

## Exercises

1. Run `attention` with `scale=0` and say what the weights become.
2. Remove `causal_mask` in `block` and explain which rule you broke.
3. Shuffle the rows of `x` without position codes and say what changes in the output.
