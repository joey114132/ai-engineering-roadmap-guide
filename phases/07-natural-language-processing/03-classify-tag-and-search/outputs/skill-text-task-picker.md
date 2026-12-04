---
name: text-task-picker
description: Use when a new text problem needs a first approach, such as sorting messages, extracting names or places, or finding the right document for a question.
---

# Text task picker

1. Ask what the output is. One label per text means classification. One tag per word means entity tagging. A ranked list of documents means search.
2. Start with the counting baseline: naive Bayes for labels and tags, TF-IDF with cosine for search. Report its score on held-out examples before trying anything bigger.
3. For search, test a paraphrase that shares no word with the right document. If every score is 0, switch to embeddings.
4. For tagging, test names the model never saw. If they are missed, add context clues or a trained tagger.
5. Hold out examples before training and report the count right, for example "6 of 6".

Return the chosen task, the baseline numbers and the failure cases. Never present a baseline as good enough without a held-out result.
