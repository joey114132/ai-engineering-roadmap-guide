# A Vector Index From Scratch

> Search millions of points by looking in only a few places, and measure what that costs.

**Type:** Build   **Prerequisites:** Vectors and Matrices   **Time:** ~15 minutes

![Cover illustration for A Vector Index From Scratch](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

Finding a book by walking every shelf is slow. A library sorts books into sections first, and you walk only to the sections nearest your topic.

You see far fewer books, so you finish sooner. A book shelved just across a section border is missed unless you also open the next section. Looking in more sections finds more of the right books but costs more walking.

## Key Terms

- **Vector**: a list of numbers that places an item, such as a sentence, as a point in space.
- **Nearest neighbour**: one of the stored points closest to the query point.
- **Index**: extra structure built ahead of time so a search can skip most points.
- **Inverted list**: one group of nearby points inside an index, named by its centre.
- **Recall**: the share of the true nearest neighbours that a search actually finds.
- **Probe count**: how many lists a search opens. More lists find more neighbours but cost more work.

## The Problem

A shop has hundreds of product vectors and a customer query. Comparing the query with every vector works, but it gets slower with every product added. How can a search skip most vectors and still find the right ones?

## The Concept

Real AI products search millions of vectors, so they accept a small loss of recall for far less work.

[![A query probing one, two, then three lists and finding its neighbours](../assets/clip.gif)](../assets/clip.mp4)

*Probing more lists lights up more points, and the search finds all five true neighbours.*

![Points are grouped into lists by their nearest centre](../assets/diagram-build.gif)

*Build once, ahead of any query.*

![A query ranks the centres and scans only the nearest lists](../assets/diagram-search.gif)

*Each query looks in only a few lists.*

![Recall and distance checks against lists probed](../assets/fig-recall-and-work.gif)

*Recall jumps by three lists while the work stays small.*

<details><summary>The math (optional)</summary>

Brute force costs N distance checks per query. The index costs L checks to rank the centres plus the points in the probed lists. Here N = 600 and L = 12.

Over 60 queries and 5 neighbours, one probe averages 56 checks at recall 0.88. Two probes cost 107 and reach 0.99. Three probes cost 160 and reach 1.00, a bit over a quarter of the brute-force work. Probing all 12 lists returns exactly the brute-force answer for 612 checks.

</details>

## Build It

Brute force sorts every point by distance. The index sorts only the points in the probed lists.

```python
def brute(points, q, k):
    return sorted(range(len(points)), key=lambda i: d2(points[i], q))[:k]

def search(index, points, q, k, nprobe):
    centres, lists = index
    probed = sorted(range(len(centres)), key=lambda j: d2(q, centres[j]))[:nprobe]
    cand = [i for j in probed for i in lists[j]]
    return sorted(cand, key=lambda i: d2(points[i], q))[:k]
```

`build` picks the centres with a few rounds of k-means, then files each point under its nearest centre.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/13-vector-databases-and-storage/01-a-vector-index-from-scratch -q
python3 phases/13-vector-databases-and-storage/01-a-vector-index-from-scratch/code/main.py
```

## Use It

Chroma runs inside your Python process or as a small server. Qdrant is a vector search engine written in Rust. Milvus offers several index types and can scale across machines. Compare any of them with the recall and distance checks from `evaluate`.

Sources: [Chroma docs](https://docs.trychroma.com/),
[Qdrant concepts](https://qdrant.tech/documentation/concepts/),
[Milvus documentation](https://milvus.io/docs).

## Ship It

`outputs/skill-tune-vector-search.md` measures recall against brute force and raises the probe count until it meets a target.

## Exercises

1. Set `LISTS` to 6 and predict whether recall at one probe rises or falls.
2. Change `K` to 10 and compare `evaluate` for one, two and three probes.
3. Set `LISTS` to 1 and say what the search becomes.
