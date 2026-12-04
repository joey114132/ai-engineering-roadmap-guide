# Chunk and Embed

> Cut a document into passages a search can match, and turn each passage into numbers.

**Type:** Build   **Prerequisites:** Python basics   **Time:** ~15 minutes

![Cover illustration for Chunk and Embed](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

RAG answers from your own files, so each file is first cut into small passages called chunks. Think of copying a textbook onto index cards, then picking the card that best matches a question.

If a card ends in the middle of a sentence, the answer is split over two cards, so neither matches well. Cutting at sentence ends keeps each answer on one card.

## Key Terms

- **Chunk**: a short passage cut from a document, small enough to compare with a question and to fit into a prompt.
- **Overlap**: the text that two neighbouring fixed-size chunks share, so a sentence near a cut may survive whole in one of them.
- **Embedding**: a list of numbers for a text, built so that texts with similar words get similar lists.
- **Cosine similarity**: a score for how closely two embeddings point the same way. Near one means similar, near zero means unrelated.

## The Problem

A PDF turns into text with line breaks inside words, and a question needs the one passage that holds its answer. Cut the text every fixed number of characters and some sentences are split. A split sentence scores lower, so the right passage can lose.

## The Concept

Search can only find what cleaning and chunking kept.

[![Two ways of cutting one text, then the score bars](../assets/clip.gif)](../assets/clip.mp4)

*Fixed-size cuts split two sentences. Whole-sentence chunks split none and score higher.*

![From a raw file to vectors](../assets/diagram-file-to-vectors.png)

*Each step hands cleaner input to the next.*

![Fixed size against whole sentences](../assets/diagram-two-cuts.png)

*Same text, same chunk count, different damage.*

![Score of every chunk against the question](../assets/fig-chunk-scores.png)

*The best chunk scores 0.48 when cut at fixed size and 0.71 when cut at sentence ends.*

<details><summary>The math (optional)</summary>

The text has five sentences. Fixed-size chunks are 75 characters long and step back 15, which gives 4 chunks and 2 split sentences. Whole-sentence packing also gives 4 chunks and splits none.

Each word is hashed with `crc32` into one of 64 slots and adds 1 there. Dividing by the vector's length makes it a unit vector, so the dot product of two vectors is their cosine similarity.

For the question "how many books can a member borrow", the best fixed chunk scores 0.48. The chunk that holds the whole answer sentence scores 0.71.

</details>

## Build It

`clean` re-joins words split at a line end. `fixed_chunks` cuts every 75 characters and steps back 15. `sentence_chunks` packs whole sentences until the next one would not fit.

```python
def clean(text):
    return re.sub(r"\s*\n\s*", " ", re.sub(r"-\n(\w)", r"\1", text)).strip()

def fixed_chunks(text, size, overlap):
    out, i = [], 0
    while True:
        j = min(i + size, len(text))
        out.append((i, j))
        if j == len(text):
            return out
        i += size - overlap
```

`embed` hashes each word into a slot and scales the vector to length one. `cosine` is then a plain dot product.

```python
def embed(text, dim=64):
    v = [0.0] * dim
    for w in re.findall(r"[a-z]+", text.lower()):
        if w not in STOP:
            v[zlib.crc32(w.rstrip("s").encode()) % dim] += 1
    n = math.sqrt(sum(x * x for x in v)) or 1.0
    return [x / n for x in v]
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/10-rag-systems/01-chunk-and-embed -q
python3 phases/10-rag-systems/01-chunk-and-embed/code/main.py
```

## Use It

A real embedding model understands meaning, not only shared words: `SentenceTransformer(...).encode(texts, normalize_embeddings=True)`. Compare its scores with `embed`, and try pypdf for the loading step.

Sources: [pypdf](https://pypdf.readthedocs.io/en/stable/), [Sentence Transformers](https://www.sbert.net/), [MTEB](https://arxiv.org/abs/2210.07316).

## Ship It

`outputs/skill-chunk-check.md` inspects a chunker's cut points and counts the sentences it splits.

## Exercises

1. Set `OVERLAP` to 30 and count the split sentences again.
2. Add a question about late fees and find its best chunk.
3. Make `embed` ignore word order on purpose, then explain why "dog bites man" and "man bites dog" match.
