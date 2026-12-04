# A Knowledge Assistant

> Build a small RAG assistant that answers from your own documents, cites its source, and says "not found" when nothing fits.

**Type:** Build   **Prerequisites:** 18/01 A Chatbot   **Time:** ~15 minutes

![Cover illustration for A Knowledge Assistant](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A knowledge assistant answers from your own papers, not from memory. Imagine a librarian who cuts every page into slips, lays the slips out, and picks the ones whose words best match your question. The answer is read from those slips with their page named. If no slip comes close, the librarian says it is not there.

## Key Terms

- **Chunk**: a short piece of a document, cut so it can be found and read on its own.
- **Embedding**: a list of numbers standing for a text, so that similar texts get similar lists.
- **Retrieval**: picking the chunks whose embeddings lie nearest the question's embedding.
- **Citation**: a tag that names the document and chunk an answer came from.
- **Recall at k**: the share of questions whose answer text appears in the top k chunks.

## The Problem

Customers ask about returns, shipping, warranty and care. The answers live in four short documents. How do you answer from them only, show where each answer came from, and refuse a question they do not cover?

## The Concept

The model may only repeat what retrieval hands it, so the quality of the chunks decides the quality of the answer.

[![Score bars grow for each chunk, one is picked, then a stray question finds none](../assets/clip.gif)](../assets/clip.mp4)

*A question scores every chunk. A football question scores none, so the answer is not found.*

![Documents become chunks, vectors and a cited answer](../assets/diagram-rag-pipeline.png)

*Only the chunks answer, never memory.*

![A score floor decides between an answer and not found](../assets/diagram-not-found.png)

*A wrong guess is worse than no answer.*

![Recall for two chunk sizes](../assets/fig-recall-by-chunk-size.png)

*Cutting 80 characters loses half the answers at the top spot.*

<details><summary>The math (optional)</summary>

Chunks overlap by 40 characters. At 80 characters the four documents make 30 chunks, and the answer text is in the top chunk for 0.50 of the six questions and in the top three for 0.83. At 200 characters they make 9 chunks and both recalls are 1.00.

A chunk's weight for a word is its count times `log(N / df) + 1`, then the vector is normalised. The cosine score of the best chunk must reach 0.15, otherwise the answer is "not found". The football question scores 0.00.

</details>

## Build It

Cut with overlap, weight words, and rank chunks by cosine score.

```python
def chunk(text, size, overlap):
    step = size - overlap
    return [text[i:i + size] for i in range(0, max(len(text) - overlap, 1), step)]

def retrieve(ix, question, k=3):
    scores = ix["mat"] @ embed(question, ix["index"], ix["idf"])
    return [(float(scores[j]), *ix["items"][j]) for j in np.argsort(-scores)[:k]]

def answer(ix, question, k=3, min_score=0.15):
    score, src, i, text = retrieve(ix, question, k)[0]
    return "not found" if score < min_score else f"{text.strip()} [{src}#{i}]"
```

`recall_at(size, k)` counts the questions whose answer text lands in the top k chunks.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/18-real-world-ai-projects/02-a-knowledge-assistant -q
python3 phases/18-real-world-ai-projects/02-a-knowledge-assistant/code/main.py
```

## Use It

A production assistant swaps these word-weight vectors for a learned embedding model and stores them in a vector database. The check is the same: recall at k on questions you wrote down.

Sources: [RAG paper](https://arxiv.org/abs/2005.11401),
[Sentence Transformers quickstart](https://www.sbert.net/docs/quickstart.html).

## Ship It

`outputs/skill-rag-assistant-check.md` reviews a RAG assistant for chunking, citations, a not-found rule and a recall check.

## Exercises

1. Add a document and a question about it, then run `recall_at`.
2. Try 500 characters and compare the length of the answers.
3. Raise `min_score` to 0.3 and find which real question turns into "not found".
