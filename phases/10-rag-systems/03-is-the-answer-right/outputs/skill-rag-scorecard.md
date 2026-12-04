---
name: rag-scorecard
description: Use when a RAG answer is wrong and you do not know whether retrieval or generation failed, or when you need recall, MRR and faithfulness numbers for a release.
---

# RAG scorecard

1. Write at least ten test questions, each with a gold passage id. Include a few that use different words than the passage.
2. Retrieve for each question and record the gold passage's rank. Report recall@1, recall@3 and MRR, and list every question whose gold passage is outside the top three.
3. For each answer, split it into sentences and mark each as supported or not by the retrieved passages. Report faithfulness and quote the unsupported sentences.
4. Sort every wrong answer into one of three: gold passage not retrieved, retrieved but ignored, or ungrounded claim.

Return the three scores and the sorted failures. A faithful answer can still be wrong, so never report faithfulness as correctness.
