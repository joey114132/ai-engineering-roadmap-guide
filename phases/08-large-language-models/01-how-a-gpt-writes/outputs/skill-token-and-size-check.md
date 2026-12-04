---
name: token-and-size-check
description: Use when you must estimate how many tokens a text costs, why a model repeats or rambles, or how many parameters a decoder-only model holds before you choose or deploy it.
---

# Token and size check

1. Count tokens with the target model's own tokenizer. The same text gives different counts on different vocabularies, and limits and bills use tokens.
2. If output repeats, the temperature is probably too low. If it drifts, it is too high. Change one dial at a time and keep the seed fixed.
3. Estimate parameters from the config: vocabulary times width for the token table, context times width for positions, then per block attention (about 4 times width squared) and MLP (about 8 times width squared).
4. Say which numbers you derived and which you read from a model card. Never quote a size you did not compute or look up.

Return the token count, the temperature advice and the parameter total with its largest part.
