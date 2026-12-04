# Stage 10: RAG systems

Retrieval-augmented generation (RAG) lets a language model answer from your own documents instead of from memory. This stage covers each part of the pipeline: loading documents, cutting them up, embedding and storing them, retrieving, reranking, and measuring the result. It combines the embeddings of stage 07 with the LLMs of stage 08, and stage 11 turns the retrieval step into one tool an agent can call.

**Before you start:** Stages 07 and 08 (embeddings, semantic search, calling an LLM), plus basic Python file handling.
**Rough effort:** 3 to 5 weeks of part-time study (rough estimate).

## Document processing

**What it is.** Document processing is everything between a raw file (PDF, HTML, slides, spreadsheet) and clean text with useful metadata such as file name and page number. PDFs are the hard case: text comes out in the wrong order, hyphenated words break, and tables turn into mush. Tools such as pypdf extract text, and heavier tools also detect layout.
**Why it matters.** Retrieval cannot find what the loader garbled, and most RAG quality problems start here, not in the model.
**Do this.** Write a loader that keeps the page number with each page of text, and a cleaner that fixes broken lines. Run it on a real PDF of your choice and look for the first thing that goes wrong.

```python
import re

def clean(text):
    text = re.sub(r"-\n(\w)", r"\1", text)          # re-join words split at line ends
    text = re.sub(r"(?<!\n)\n(?!\n)", " ", text)    # single newline becomes a space
    return re.sub(r"[ \t]+", " ", text).strip()

def load_pdf(path):
    from pypdf import PdfReader
    pages = PdfReader(path).pages
    return [{"page": i + 1, "text": clean(p.extract_text() or "")} for i, p in enumerate(pages)]

print(clean("Retrieval-aug-\nmented generation\nmixes search and\ngeneration."))
```

**Tick it when** the demo line prints one clean sentence, and you have a note on one thing your PDF broke (a table, a column, a footer) and how you would fix it.
**Read:** [pypdf documentation](https://pypdf.readthedocs.io/en/stable/) and [Unstructured documentation](https://docs.unstructured.io/).

## Embeddings

**What it is.** An embedding model maps a piece of text to a vector so that texts with similar meaning have vectors that point in similar directions. Retrieval compares the query vector with the document vectors. Many models expect a short instruction prefix on queries, so read each model card.
**Why it matters.** The embedding model sets the ceiling for retrieval quality, and its vector size sets your storage and speed.
**Do this.** Embed a few sentences with normalization turned on and confirm that for normalized vectors the dot product equals cosine similarity.

```python
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("BAAI/bge-small-en-v1.5")
texts = ["The cat sat on the mat", "A kitten rested on a rug", "Stock markets fell sharply"]
E = model.encode(texts, normalize_embeddings=True)
print(E.shape, np.linalg.norm(E, axis=1).round(3))
print((E @ E.T).round(2))
```

**Tick it when** all norms print as 1.0, and the cat and kitten sentences are closer to each other than either is to the stock sentence.
**Read:** [Sentence Transformers documentation](https://www.sbert.net/) and [MTEB: Massive Text Embedding Benchmark](https://arxiv.org/abs/2210.07316).

## Vector databases

**What it is.** A vector database stores embeddings and finds the nearest ones to a query vector. Exact search compares the query with every vector, which is fine up to a few hundred thousand vectors. Approximate indexes such as HNSW trade a little accuracy for large speed gains. Many systems add filters on metadata and persistence on disk.
**Why it matters.** You need to know when plain NumPy is enough and when you need an index, because the extra service is only worth it past a certain size.
**Do this.** Write exact top-k search in NumPy on 50,000 random vectors and time it. Then run the same query through FAISS and compare the ids.

```python
import time
import numpy as np

rng = np.random.default_rng(0)
D = rng.normal(size=(50_000, 384)).astype(np.float32)
D /= np.linalg.norm(D, axis=1, keepdims=True)
q = D[123] + 0.05 * rng.normal(size=384).astype(np.float32)
t = time.perf_counter()
top = np.argsort(-(D @ q))[:5]
print(top, f"{(time.perf_counter() - t) * 1000:.1f} ms")
# FAISS (separate install): index = faiss.IndexFlatIP(384); index.add(D); _, ids = index.search(q[None], 5)
```

**Tick it when** the top result is id 123, and you have a timing you can compare against FAISS and write down.
**Read:** [FAISS wiki](https://github.com/facebookresearch/faiss/wiki) and [Efficient and robust approximate nearest neighbor search using HNSW](https://arxiv.org/abs/1603.09320).

## Chunking strategies

**What it is.** Chunking splits documents into passages small enough to embed and to fit into a prompt. Fixed-size chunks with overlap are simple but cut sentences. Recursive splitters try paragraph breaks first, then sentences, then words. Structure-aware splitters follow headings. Chunks that are too small lose context, and chunks that are too large blur the embedding.
**Why it matters.** Chunk size is one of the first settings to tune, and it changes recall as much as the choice of embedding model.
**Do this.** Implement fixed-size chunking with overlap and look at where it cuts. Then compare it with a recursive splitter on the same text.

```python
def chunk(text, size, overlap):
    step = size - overlap
    return [text[i:i + size] for i in range(0, max(len(text) - overlap, 1), step)]

text = " ".join(f"Sentence number {i} explains one small idea about retrieval." for i in range(8))
for c in chunk(text, 90, 20):
    print(repr(c))
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# RecursiveCharacterTextSplitter(chunk_size=90, chunk_overlap=20).split_text(text)
```

**Tick it when** you can point at a chunk boundary that cuts a sentence in half, and show that the recursive splitter does so less often.
**Read:** [LangChain: text splitters](https://python.langchain.com/docs/concepts/text_splitters/) and [LlamaIndex: node parsers](https://docs.llamaindex.ai/en/stable/module_guides/loading/node_parsers/).

## Retrieval strategies

**What it is.** The basic strategy is top-k nearest chunks. Variants fix its weaknesses. Maximal marginal relevance (MMR) trades relevance against redundancy so you do not get five copies of one passage. Query rewriting turns a vague question into a better search query, and multi-query retrieval searches with several versions and merges the results.
**Why it matters.** Plain top-k often returns near-duplicates, which wastes the limited context in the prompt.
**Do this.** Implement MMR in NumPy and compare it with plain top-3 on vectors where three are near-duplicates.

```python
import numpy as np

def mmr(q, D, k, lam=0.5):
    sims, chosen, cand = D @ q, [], list(range(len(D)))
    while cand and len(chosen) < k:
        def score(i):
            red = max((D[i] @ D[j] for j in chosen), default=0.0)
            return lam * sims[i] - (1 - lam) * red
        best = max(cand, key=score)
        chosen.append(best)
        cand.remove(best)
    return chosen

rng = np.random.default_rng(1)
base = rng.normal(size=16)
D = np.array([base + 0.01 * rng.normal(size=16) for _ in range(3)] + [rng.normal(size=16) for _ in range(3)])
D /= np.linalg.norm(D, axis=1, keepdims=True)
q = base / np.linalg.norm(base)
print("plain:", np.argsort(-(D @ q))[:3].tolist(), " mmr:", mmr(q, D, 3))
```

**Tick it when** plain top-3 returns the three near-duplicates (ids 0 to 2) and MMR swaps at least one of them for a different vector (ids 3 to 5).
**Read:** [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401) and [Dense Passage Retrieval for Open-Domain Question Answering](https://arxiv.org/abs/2004.04906).

## Reranking

**What it is.** A reranker rescores the top candidates with a more accurate but slower model. A bi-encoder embeds the query and each document separately, which is fast. A cross-encoder reads the query and one document together, which is slower and usually much better at ordering. The common pattern is to retrieve 50 candidates cheaply and rerank them to the best 5.
**Why it matters.** Reranking is often the cheapest large gain in a RAG system, because it fixes ordering mistakes the embedding model makes.
**Do this.** Score a handful of candidate passages against one query with a small cross-encoder and look at how the order changes from a plain embedding search.

```python
from sentence_transformers import CrossEncoder

ce = CrossEncoder("cross-encoder/ms-marco-MiniLM-L6-v2")
query = "how do I reset my password"
cands = ["Password rules: at least 12 characters.",
         "To reset your password, click 'Forgot password' on the sign-in page.",
         "Our office is closed on public holidays."]
scores = ce.predict([(query, c) for c in cands])
for s, c in sorted(zip(scores, cands), reverse=True):
    print(round(float(s), 2), c)
```

**Tick it when** the sentence that actually answers the question ranks first, and you can say what a cross-encoder sees that a bi-encoder does not.
**Read:** [Sentence Transformers: cross-encoders](https://www.sbert.net/examples/applications/cross-encoder/README.html) and [Passage Re-ranking with BERT](https://arxiv.org/abs/1901.04085).

## Hybrid search

**What it is.** Hybrid search combines keyword search such as BM25 with vector search. Keywords catch exact terms like error codes and product names that embeddings blur, and vectors catch paraphrases that keywords miss. Reciprocal rank fusion (RRF) merges the two ranked lists by adding up 1 divided by (k plus rank) for each document.
**Why it matters.** Real queries mix both kinds, and hybrid search is a dependable default for document collections full of identifiers.
**Do this.** Implement BM25 and RRF from scratch, then fuse a keyword ranking with a hand-written "vector" ranking.

```python
import math
from collections import Counter

def bm25(query, docs, k1=1.5, b=0.75):
    toks = [d.lower().split() for d in docs]
    avg = sum(map(len, toks)) / len(toks)
    df = Counter(w for t in toks for w in set(t))
    out = []
    for t in toks:
        tf, s = Counter(t), 0.0
        for w in query.lower().split():
            if w in tf:
                idf = math.log((len(docs) - df[w] + 0.5) / (df[w] + 0.5) + 1)
                s += idf * tf[w] * (k1 + 1) / (tf[w] + k1 * (1 - b + b * len(t) / avg))
        out.append(s)
    return out

def rrf(rankings, k=60):
    s = Counter()
    for r in rankings:
        for rank, doc in enumerate(r):
            s[doc] += 1 / (k + rank + 1)
    return [d for d, _ in s.most_common()]

docs = ["error E1234 means the disk is full", "free up space when storage runs out", "how to change your avatar"]
kw = sorted(range(3), key=lambda i: -bm25("E1234", docs)[i])
vec = [1, 2, 0]   # pretend the dense model blurred the error code, so doc 0 is last
print(kw, vec, rrf([kw, vec]))
```

**Tick it when** BM25 puts document 0 first for "E1234", the dense list puts document 0 last, and the fused list keeps documents 0 and 1 above document 2.
**Read:** [Reciprocal Rank Fusion outperforms Condorcet and individual rank learning methods](https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf) and [rank_bm25 on GitHub](https://github.com/dorianbrown/rank_bm25).

## RAG evaluation

**What it is.** RAG evaluation measures two things separately: did retrieval find the right passages, and did the answer use them faithfully. Retrieval metrics such as recall@k and mean reciprocal rank (MRR) need a set of questions with known correct passages. Answer metrics check faithfulness to the context and relevance to the question, often with an LLM as judge.
**Why it matters.** Without a test set you cannot tell whether a change to chunking, embeddings or prompts helped, so every tuning decision becomes a guess.
**Do this.** Write recall@k and MRR in plain Python and check them on three hand-made queries. Then build a real set of 20 questions for your own documents.

```python
def recall_at_k(results, gold, k):
    return sum(g in r[:k] for r, g in zip(results, gold)) / len(gold)

def mrr(results, gold):
    total = 0.0
    for r, g in zip(results, gold):
        total += 1 / (r.index(g) + 1) if g in r else 0.0
    return total / len(gold)

results = [["a", "b", "c"], ["x", "y", "z"], ["q", "r", "s"]]
gold = ["a", "z", "none"]
print("recall@1:", round(recall_at_k(results, gold, 1), 2), "recall@3:", round(recall_at_k(results, gold, 3), 2))
print("MRR:", round(mrr(results, gold), 2))
```

**Tick it when** the script prints recall@1 of 0.33, recall@3 of 0.67 and MRR of 0.44, and you have a file of 20 questions with gold passages for your own corpus.
**Read:** [RAGAS: Automated Evaluation of Retrieval Augmented Generation](https://arxiv.org/abs/2309.15217) and [Ragas documentation](https://docs.ragas.io/).

## Stage project

Build a question-answering system over a folder of your own documents, with a measured retrieval score. One to two days.

1. Load 20 or more documents (PDFs, markdown or text) with page or section metadata, and clean the text.
2. Chunk them, embed them with a local model, and store the vectors in FAISS or a NumPy array.
3. Retrieve with BM25 and vectors, fuse with RRF, and rerank the top 20 with a cross-encoder.
4. Pass the top 4 chunks to an LLM with an instruction to answer only from them and to cite the source.
5. Write 20 questions with the correct source passage, and report recall@5 and MRR for plain vector search, hybrid search, and hybrid plus reranking.

**Done when** one command answers a question with citations, and a table shows the three retrieval variants side by side with their scores.
