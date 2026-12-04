---
name: hybrid-search-check
description: Use when a retriever misses exact codes or names, when you combine keyword and meaning search, or when you need to explain why a reranked order differs from a fused one.
---

# Hybrid search check

1. Run one question that is an exact code or name, and one that paraphrases a passage. Print each list's top five document ids.
2. Note which list finds which. A meaning-only list usually loses codes; a keyword-only list usually loses synonyms.
3. Fuse the lists with rank fusion. Check that both finders stay in the top two, and say whether the fused order contains a tie.
4. Rerank only the top few with a model that reads the question and passage together. Report which document it moved to first and why.

Return the lists, the fused order, the reranked order and the cost of reranking per passage. Never rerank the whole corpus.
