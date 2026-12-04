---
name: attention-debug
description: Use when a transformer or attention layer gives odd results, such as ignoring context, leaking future tokens, or ignoring word order.
---

# Attention debug

1. Print the attention weights for one example. Each row must sum to 1 and be non-negative.
2. Check the mask: in a left-to-right model, every weight above the diagonal must be exactly 0.
3. Check the scale: scores should be divided by the square root of the vector size, or softmax saturates and one word takes everything.
4. Check positions: shuffle the input tokens. If the output changes only by the same shuffle, no position information is reaching attention.
5. Check the block: each sublayer result must be added back to its input.

Report which check failed, with the numbers. Do not change the model until a check points at a cause.
