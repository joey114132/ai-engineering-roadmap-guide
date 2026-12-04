---
name: gradient-check
description: Use when you wrote or changed a backward pass or a loss by hand, or when a network trains but the loss will not fall, and you need to confirm the gradients are right before blaming the data or the learning rate.
---

# Gradient check

1. Take a tiny input batch and tiny weights, so every weight can be nudged one at a time.
2. For each weight, compute `(L(w+e) - L(w-e)) / 2e` with `e` near 1e-6. This is the slow, trusted gradient.
3. Compare it with the backward pass. Report the largest absolute gap. Under 1e-6 is a match.
4. If any weight disagrees, fix the backward pass before touching the learning rate or the data. Also check the loss falls on one small step and rises when the rate is huge.

Return the largest gap, the weight where it occurs, and whether one downhill step lowered the loss. Never change the loss to make the check pass.
