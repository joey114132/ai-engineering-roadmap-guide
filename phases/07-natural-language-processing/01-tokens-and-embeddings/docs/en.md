# Tokens and Embeddings

> Turn text into pieces and numbers, and see why similar words end up close together.

**Type:** Build   **Prerequisites:** vectors and matrices, a neural network from scratch   **Time:** ~15 minutes

![Cover illustration for Tokens and Embeddings](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A model reads numbers, not letters. A tokenizer cuts text into pieces, the way you split a long word into syllables you already know, and gives each piece a number.

Each piece then gets a short list of numbers. Words used in similar sentences get similar lists, because the lists are built from which words appear near each other.

## Key Terms

- **Token**: one piece of text the model sees, such as a word, a word part or a single character.
- **Vocabulary**: the full list of tokens a model knows, each with its own number.
- **BPE**: byte-pair encoding. It builds tokens by repeatedly gluing the most common neighbouring pair.
- **Embedding**: a short list of numbers standing for a token, placed so similar tokens sit near each other.
- **Cosine similarity**: how closely two vectors point the same way, from -1 to 1.

## The Problem

A model cannot take a raw word, and no list holds every word. A word such as "walker" may never appear in training. How can text become numbers that keep its meaning, even for new words?

## The Concept

Every language model starts here: tokens decide what the model sees, and embeddings decide what it treats as alike.

[![Letters merge step by step into word pieces](../assets/clip.gif)](../assets/clip.mp4)

*Each merge glues the most common pair, and the token count falls.*

![Text is split into tokens, then looked up as vectors](../assets/diagram-text-to-vectors.gif)

*Tokens are looked up as vectors.*

![BPE counts pairs, glues one, and repeats](../assets/diagram-bpe-loop.gif)

*One loop builds the whole vocabulary.*

![Token count against merges, and a map of word vectors](../assets/fig-merges-and-map.gif)

*Animals and foods separate on the map.*

<details><summary>The math (optional)</summary>

The first merge is `a` + `l`, which appears 24 times in the toy corpus. After 7 merges the corpus of 150 letters needs 48 tokens, and `walking` is `walk | ing`. The unseen `walker` becomes `walk | e | r`, so nothing is lost.

For embeddings, count which words appear within 2 words of each other, keep `max(log(p(w,c) / (p(w) p(c))), 0)`, and squeeze to 2 numbers with an SVD. Cosine between `cat` and `dog` is above 0.9, and between `cat` and `apple` below 0.2.

</details>

## Build It

Glue the top pair, repeat, then replay the glue order on any word.

```python
def learn_bpe(words, n):
    words, merges = {tuple(w): f for w, f in words.items()}, []
    for _ in range(n):
        counts = pair_counts(words)
        merges.append(max(counts, key=counts.get))
        words = {merge(w, merges[-1]): f for w, f in words.items()}
    return merges

def encode(word, merges):
    w = tuple(word)
    for pair in merges:
        w = merge(w, pair)
    return w
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/07-natural-language-processing/01-tokens-and-embeddings -q
python3 phases/07-natural-language-processing/01-tokens-and-embeddings/code/main.py
```

## Use It

The Hugging Face `tokenizers` library trains BPE at scale. Train it on `WORDS` and compare how it splits `walker`.

Sources: [Hugging Face tokenizers](https://huggingface.co/docs/tokenizers/index),
[BPE for subword units](https://arxiv.org/abs/1508.07909),
[word2vec](https://arxiv.org/abs/1301.3781).

## Ship It

`outputs/skill-tokenizer-check.md` shows how a text splits into tokens and flags words that shatter into letters.

## Exercises

1. Run `learn_bpe(WORDS, 10)` and say what `encode("walking", ...)` returns.
2. Encode "xyz" and explain why it is still covered.
3. Print `nearest("soup", vocab, E)` and say whether it is a food.
