# Retrieve and Rerank

> Search by meaning and by exact words, merge the lists, then let a careful reader pick the best passage.

**Type:** Build   **Prerequisites:** Chunk and Embed   **Time:** ~15 minutes

![Cover illustration for Retrieve and Rerank](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

Searching a library has two tools. A librarian who knows topics hands you books on the same idea, but an unfamiliar part number means nothing to them. A card index matches the exact number, yet misses books that use other words.

Asking both and merging the answers keeps the right book near the top. A final reader who sees your question beside each book then picks the best one.

## Key Terms

- **Vector search**: finding the stored vectors closest to a query vector. Exact search scores every one; approximate indexes skip most of them.
- **BM25**: a keyword score that rewards rare words found in a passage and trims the bonus for long passages.
- **Rank fusion**: merging ranked lists. Each document earns one over (sixty plus its rank) from every list it appears in.
- **Reranker**: a second model that reads the question and one passage together and scores the pair. It runs on the top few results only.

## The Problem

Someone asks what error E1234 means. A meaning search ranks the page for a different error first, because it cannot read the code. A keyword search finds the right page, but it would miss a question phrased in synonyms.

## The Concept

Real questions mix ideas and exact names, so a retriever should use both and then check the finalists closely.

[![Seven passages change places across four steps](../assets/clip.gif)](../assets/clip.mp4)

*Doc 3 starts first, doc 0 draws level, and the reranker puts doc 0 on top.*

![One question through the pipeline](../assets/diagram-hybrid-pipeline.gif)

*Two searches run side by side, then fusion and reranking.*

![Each search covers the other's gap](../assets/diagram-search-gaps.gif)

*Meaning search misses the code, and keyword search keeps it.*

![Rank of three documents at each step](../assets/fig-rank-by-step.gif)

*Doc 0 and doc 3 swap places until the reranker settles it.*

<details><summary>The math (optional)</summary>

BM25 adds, for each query word, `idf × tf × (k1 + 1) / (tf + k1 × (1 - b + b × length / average))`, with k1 = 1.5 and b = 0.75.

Rank fusion gives a document the sum of 1 / (60 + rank) over the lists. Doc 3 is first and doc 0 second in the meaning list, and the order flips in the keyword list. Both earn 1 / 61 + 1 / 62, a tie.

The reranker's coverage score is the share of query words found in the passage. For "what does E1234 mean", doc 0 covers both words (1.0) and doc 3 only "mean" (0.5).

</details>

## Build It

`dense_rank` scores every stored vector and sorts. `bm25_rank` does the same with word counts. `rrf` merges the lists, and `rerank` re-sorts the top few by `coverage`.

```python
def rrf(rankings, k=60):
    score = {}
    for r in rankings:
        for pos, i in enumerate(r, 1):
            score[i] = score.get(i, 0) + 1 / (k + pos)
    return sorted(score, key=lambda i: -score[i])

def coverage(query, doc):
    q = set(words(query))
    return len(q & set(words(doc))) / len(q)
```

The meaning vector ignores codes like E1234 on purpose. That is the weakness the keyword list repairs.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/10-rag-systems/02-retrieve-and-rerank -q
python3 phases/10-rag-systems/02-retrieve-and-rerank/code/main.py
```

## Use It

A real reranker is a cross-encoder model from Sentence Transformers. It replaces `coverage` and sees the question and passage as one input. Compare its order with ours.

Sources: [cross-encoders](https://www.sbert.net/examples/applications/cross-encoder/README.html), [rank fusion paper](https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf), [Passage Re-ranking with BERT](https://arxiv.org/abs/1901.04085).

## Ship It

`outputs/skill-hybrid-search-check.md` tests a retriever on exact codes and on paraphrases, then checks the fused and reranked order.

## Exercises

1. Change `QUERY` to "pump pressure" and see which list changes most.
2. Add a third ranking, shortest passage first, and watch the fused order.
3. Say why `coverage` cannot replace a real reranker on long passages.
