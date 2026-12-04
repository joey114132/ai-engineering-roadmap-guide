# Stage 13: Vector databases & storage

Stage 10 showed you what a vector search does inside a RAG system. This stage is about running that search as a real piece of infrastructure: picking a store, loading data, filtering, and measuring how much accuracy you give up for speed. It feeds stage 14, where you put an API in front of the store, and stage 16, where you deploy it.

**Before you start:** Stage 7 (embeddings and semantic search), stage 10 (RAG basics), SQL from stage 2, NumPy from stage 3.
**Rough effort:** about 2 to 4 weeks part-time (rough).

## Pinecone

**What it is.** Pinecone is a managed vector database. You send it vectors and metadata over an API, and it stores them in an index and answers nearest-neighbour queries. You do not run any servers yourself.

**Why it matters.** Many teams start with a managed store because there is nothing to operate. You need to know what it hides from you (index type, memory, scaling) and what it makes you pay for.

**Do this.** Create a starter account and an API key, then create a serverless index whose dimension matches your embedding model. Upsert a handful of vectors with metadata, query with a metadata filter, and read the response. Delete the index at the end so it does not keep running.

```python
import os
from pinecone import Pinecone, ServerlessSpec

pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])
pc.create_index(name="demo", dimension=4, metric="cosine",
                spec=ServerlessSpec(cloud="aws", region="us-east-1"))
index = pc.Index("demo")
index.upsert(vectors=[
    {"id": "a", "values": [1, 0, 0, 0], "metadata": {"lang": "en"}},
    {"id": "b", "values": [0, 1, 0, 0], "metadata": {"lang": "de"}},
])
res = index.query(vector=[1, 0.1, 0, 0], top_k=2,
                  filter={"lang": {"$eq": "en"}}, include_metadata=True)
print(res["matches"])
```

If the region or cloud is not offered for your account, the docs list the valid values.

**Tick it when** your query returns only the vector whose metadata matches the filter, and you have deleted the index.
**Read:** [Pinecone docs, overview](https://docs.pinecone.io/guides/get-started/overview)

## Weaviate

**What it is.** Weaviate is an open-source vector database that stores objects (a record with properties) and their vectors together. It can compute embeddings itself through modules, or accept vectors you computed. It also supports hybrid search, which mixes keyword and vector scores.

**Why it matters.** Weaviate shows the "object database with vectors" design, where one query can combine properties, filters and vector similarity. Many production RAG systems need that mix.

**Do this.** Start Weaviate locally with Docker using the quickstart in the docs. Create a collection that expects your own vectors, insert three objects, and run a vector query. Then run a hybrid query and compare the ranking.

```python
import weaviate
from weaviate.classes.config import Configure

client = weaviate.connect_to_local()
try:
    docs = client.collections.create(
        "Doc", vector_config=Configure.Vectors.self_provided())
    docs.data.insert(properties={"text": "cats"}, vector=[1, 0, 0])
    docs.data.insert(properties={"text": "dogs"}, vector=[0, 1, 0])
    res = docs.query.near_vector(near_vector=[1, 0.1, 0], limit=1)
    print(res.objects[0].properties)
finally:
    client.close()
```

Older client releases spelled the collection argument `vectorizer_config`, so match the code to the client version you installed.

**Tick it when** the query returns the "cats" object and you can explain what hybrid search changed in the ranking.
**Read:** [Weaviate documentation](https://docs.weaviate.io/weaviate)

## Milvus

**What it is.** Milvus is an open-source vector database built to scale across many machines. It offers several index types and can run in a small local mode for development.

**Why it matters.** Milvus is the usual example of a store designed for very large collections. Reading its docs teaches you the vocabulary of index types and the trade-offs between them.

**Do this.** Install the Python client and open a local database file, which uses Milvus Lite. Create a collection, insert a few rows, and search with an output field. Then read the docs page on index types and write down in two sentences when you would pick HNSW over a flat index.

```python
from pymilvus import MilvusClient

client = MilvusClient("./milvus_demo.db")
client.create_collection(collection_name="demo", dimension=4)
client.insert(collection_name="demo", data=[
    {"id": 0, "vector": [1, 0, 0, 0], "text": "cats"},
    {"id": 1, "vector": [0, 1, 0, 0], "text": "dogs"},
])
res = client.search(collection_name="demo", data=[[1, 0.1, 0, 0]],
                    limit=1, output_fields=["text"])
print(res[0])
```

**Tick it when** the search returns the "cats" row and your two-sentence note on index types exists.
**Read:** [Milvus documentation](https://milvus.io/docs)

## Chroma

**What it is.** Chroma is an open-source embedding database aimed at getting started fast. It runs inside your Python process or as a small server, and it can embed documents for you.

**Why it matters.** Chroma is the lowest-friction way to prototype retrieval. Its limits (single node, simple filters) also show you what you will want when a prototype grows up.

**Do this.** Create an in-memory client, add three documents with your own embeddings and a metadata field, and query with a `where` filter. Chroma's default distance is L2, so check the docs for how to switch a collection to cosine and see whether your ranking changes.

```python
import chromadb

client = chromadb.Client()
col = client.create_collection("notes")
col.add(ids=["a", "b", "c"],
        embeddings=[[1, 0, 0], [0, 1, 0], [0.9, 0.1, 0]],
        documents=["cats", "dogs", "kittens"],
        metadatas=[{"src": "x"}, {"src": "x"}, {"src": "y"}])
res = col.query(query_embeddings=[[1, 0.05, 0]], n_results=2,
                where={"src": "x"})
print(res["documents"][0])
```

**Tick it when** the filtered query never returns "kittens" and you have tried both distance settings.
**Read:** [Chroma docs](https://docs.trychroma.com/)

## Qdrant

**What it is.** Qdrant is an open-source vector search engine written in Rust. Each point has an id, a vector and a free-form payload, and filters on the payload run during the search rather than after it.

**Why it matters.** Filtering during the search is what keeps results correct when you ask for "the nearest chunks from this customer's documents". Filtering after the search can return too few results or none.

**Do this.** Use the in-memory mode of the Python client. Create a collection, upsert points with a payload, and query with a filter. Then upsert 1,000 random points and check that the filtered query still returns the number of results you asked for.

```python
from qdrant_client import QdrantClient, models

client = QdrantClient(":memory:")
client.create_collection("demo", vectors_config=models.VectorParams(
    size=3, distance=models.Distance.COSINE))
client.upsert("demo", points=[
    models.PointStruct(id=1, vector=[1, 0, 0], payload={"lang": "en"}),
    models.PointStruct(id=2, vector=[0.9, 0.1, 0], payload={"lang": "de"}),
])
res = client.query_points("demo", query=[1, 0, 0], limit=1,
    query_filter=models.Filter(must=[models.FieldCondition(
        key="lang", match=models.MatchValue(value="de"))]))
print(res.points)
```

**Tick it when** the filtered query returns point 2 even though point 1 is closer, and the 1,000-point test returns the full count.
**Read:** [Qdrant documentation, concepts](https://qdrant.tech/documentation/concepts/)

## PostgreSQL + pgvector

**What it is.** pgvector is an extension that adds a vector column type and similarity operators to PostgreSQL. You can store vectors next to your normal rows and join, filter and back them up like any other table. It supports exact search and approximate indexes such as HNSW.

**Why it matters.** If your data already lives in Postgres, pgvector removes a whole system from your architecture. It is often the right default until your vector count or latency target says otherwise.

**Do this.** Run a Postgres image that includes pgvector, enable the extension, create a table, add an HNSW index, and run a nearest-neighbour query. Then run `EXPLAIN` to see whether the index is used.

```python
import psycopg  # pip install "psycopg[binary]"

with psycopg.connect("postgresql://postgres:pw@localhost:5432/postgres") as conn:
    conn.execute("CREATE EXTENSION IF NOT EXISTS vector")
    conn.execute("CREATE TABLE IF NOT EXISTS items "
                 "(id bigserial PRIMARY KEY, body text, embedding vector(3))")
    conn.execute("INSERT INTO items (body, embedding) VALUES "
                 "('cats', '[1,0,0]'), ('dogs', '[0,1,0]')")
    conn.execute("CREATE INDEX IF NOT EXISTS items_hnsw ON items "
                 "USING hnsw (embedding vector_cosine_ops)")
    rows = conn.execute("SELECT body FROM items "
                        "ORDER BY embedding <=> '[1,0.1,0]' LIMIT 1").fetchall()
    print(rows)
```

**Tick it when** the query returns "cats" and you can explain what `<=>` computes and why the index operator class must match it.
**Read:** [pgvector README](https://github.com/pgvector/pgvector), [HNSW paper](https://arxiv.org/abs/1603.09320)

## Stage project

Compare three stores against an exact baseline on the same data (half a day to a day).

1. Embed about 2,000 short texts with a small embedding model from stage 7, or use random vectors if you only care about the mechanics. Save the matrix as a NumPy file.
2. Write an exact search with NumPy: normalise the vectors, take dot products, and sort with `np.argsort`. Run 100 query vectors and keep the top 10 ids for each. This is your ground truth.
3. Load the same vectors into Qdrant (local mode), Chroma and Postgres with pgvector and an HNSW index. For each store, run the 100 queries and compute recall@10 against step 2, plus median latency.
4. In pgvector, change `hnsw.ef_search` with `SET` and record how recall and latency move.
5. Add a metadata field to every vector and run one filtered query in each store. Note which store returns fewer than 10 results, if any.

Done when you have one table with recall@10 and latency for each store, one sentence on the effect of `ef_search`, and a short note on which store you would pick for your own project and why.
