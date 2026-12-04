---
name: tokenizer-check
description: Use when a model handles some words or languages badly, when text costs more tokens than expected, or when you need to see how a tokenizer splits a sample before choosing or training one.
---

# Tokenizer check

1. Take a small sample of real inputs, including rare words, names, numbers and the languages you serve.
2. Split each with the tokenizer. Report tokens per word and flag any word that shatters into single letters or bytes.
3. If a whole group of words shatters, the vocabulary was built on different text. Say so, and suggest training or choosing a tokenizer on matching data.
4. For embeddings, check the nearest neighbours of a few known words and confirm related words are closer than unrelated ones, using cosine similarity.

Return the split table, the worst words, and the nearest-neighbour check. Never change the sample to make the split look good.
