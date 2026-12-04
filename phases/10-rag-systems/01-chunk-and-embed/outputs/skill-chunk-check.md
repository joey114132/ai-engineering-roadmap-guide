---
name: chunk-check
description: Use when a RAG answer is half right, when you pick a chunk size or overlap, or when you want to know how many sentences a chunker splits.
---

# Chunk check

1. Clean first. Re-join hyphenated line ends and turn line breaks into spaces, then print a sample.
2. Run the chunker and list each chunk's start and end. Count the sentences that no single chunk holds whole.
3. Embed one real question and every chunk. Print the best chunk and its cosine score, and say whether it holds the whole answer sentence.
4. If the answer is split, cut at sentence ends or raise the overlap, then repeat step 3.

Return the cut points, the split-sentence count before and after, and the top chunk with its score. Never edit the source document to make a chunk fit.
