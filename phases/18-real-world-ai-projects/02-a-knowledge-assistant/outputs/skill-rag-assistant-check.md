---
name: rag-assistant-check
description: Use when building or reviewing a retrieval-augmented assistant that answers from your own documents: chunking, citations, a not-found rule and a recall check.
---

# RAG assistant check

1. Chunk with overlap. Record the chunk size, the overlap and how many chunks each document makes.
2. Write questions with the exact answer text that must appear in the retrieved chunks. Measure recall at 1 and at 3 for at least two chunk sizes and report both.
3. Require a citation on every answer, naming the chunk. Verify that the cited chunk really holds the answer text.
4. Set a score floor so a question the documents do not cover returns "not found". Test it with one outside question.
5. Treat retrieved text as untrusted data when it goes into a prompt.

Return the recall table, the citation check and the not-found test. Never lower the floor to make a test pass.
