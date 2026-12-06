# Filters, Storage and Choice

> Keep a search honest when it has rules, and keep the vectors affordable to store.

**Type:** Build   **Prerequisites:** A Vector Index From Scratch   **Time:** ~15 minutes

![Cover illustration for Filters, Storage and Choice](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

You ask a shop assistant for the five shirts nearest your taste, but only in one size. If the assistant grabs the five nearest shirts first and then removes the wrong sizes, you may hold one shirt or none.

If the assistant sets aside the right size first and then picks the five nearest, you always hold five. Order decides whether the results run out.

## Key Terms

- **Metadata filter**: a rule on an item's labels, such as size or date, that every result must pass.
- **Selectivity**: the share of items that pass a filter. A small share means a strict filter.
- **Post-filter**: search first, then drop the results that fail the rule.
- **Pre-filter**: apply the rule first, then search only the items that pass it.
- **Quantization**: storing each number with fewer bits to save memory, at the cost of small rounding errors.

## The Problem

A shop search must return the five nearest products, but only products in stock. Sometimes the page shows two items or none. Why does the same search work for some filters and fail for others?

## The Concept

Real AI products almost always search with a filter such as customer, date or language, so the order of filter and search decides whether results run out.

[![A filter tightening from all points to two percent, with results vanishing for the post-filter](../assets/clip.gif)](../assets/clip.mp4)

*As the filter tightens, filter-after-search drops to zero results and filter-before-search keeps five.*

![Two orders of filter and search](../assets/diagram-order.gif)

*Same filter, different order.*

![A choice between PostgreSQL, a managed service and an engine](../assets/diagram-choice.gif)

*Start from where your rows already live.*

![Results returned against filter share, and memory for float32 against int8](../assets/fig-filters-and-memory.gif)

*Post-filtering runs dry, and int8 saves three quarters of the memory.*

<details><summary>The math (optional)</summary>

If a filter keeps a share s of points at random, each of the five nearest passes with probability s. Post-filtering returns about 5s results: 5 × 0.25 = 1.25, and the measured mean is 1.32 over 60 queries. Pre-filtering returns 5 whenever at least 5 points pass.

Memory is n × dim × bytes per number: 1,000,000 × 768 × 4 = 3,072,000,000 bytes as float32 and 768,000,000 as int8. int8 maps the largest number to 127, so rounding is at most half a step. Recall stays 0.975 on the lesson's 16-number vectors.

</details>

## Build It

Both filters use the same nearest search. Only the order differs.

```python
def post_filter(points, tags, q, k, s):
    return [i for i in nearest(points, q, k) if tags[i] < s]

def pre_filter(points, tags, q, k, s):
    return nearest(points, q, k, [i for i in range(len(points)) if tags[i] < s])
```

`to_int8` scales the biggest number to 127 and rounds every number to a whole step.

```python
scale = max(abs(x) for v in vecs for x in v) / 127
codes = [[round(x / scale) for x in v] for v in vecs]
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/13-vector-databases-and-storage/02-filters-storage-and-choice -q
python3 phases/13-vector-databases-and-storage/02-filters-storage-and-choice/code/main.py
```

## Use It

Qdrant runs payload filters during the search, not after it. Pinecone is a managed vector database that stores metadata with each vector. Weaviate adds hybrid search, which mixes keyword and vector scores. pgvector adds a vector column to PostgreSQL, so ordinary SQL filters apply. Compare them with `pre_filter`.

Sources: [Qdrant concepts](https://qdrant.tech/documentation/concepts/),
[Pinecone overview](https://docs.pinecone.io/guides/get-started/overview),
[Weaviate documentation](https://docs.weaviate.io/weaviate),
[pgvector README](https://github.com/pgvector/pgvector).

## Ship It

`outputs/skill-choose-a-vector-store.md` checks filter order, memory size and where the vectors should live.

## Exercises

1. Make `post_filter` fetch `4 * k` neighbours before dropping, and measure it at 25%.
2. Set the filter share to 0.005, so about three points pass, and say what `pre_filter` returns.
3. Work out float32 memory for ten million vectors of 384 numbers, then check with `vector_bytes`.
