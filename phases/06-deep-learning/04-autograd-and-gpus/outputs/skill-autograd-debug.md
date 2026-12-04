---
name: autograd-debug
description: Use when a model's gradients look wrong or are all zero, when a hand-built or custom backward pass needs checking, or when gradients grow across repeated backward calls.
---

# Autograd debug

1. Pick a tiny input and a few weights. Compute the output and call backward once.
2. For each weight w, compute `(f(w+e) - f(w-e)) / 2e` with `e` near 1e-6 and compare it with the stored gradient.
3. If a gradient is zero, check the graph is connected: every input must be reachable from the output through recorded operations. Values copied out of the graph break it.
4. If gradients grow between steps, they were not zeroed before the next backward call.

Return the largest gap, the failing weight, and the likely cause. Never edit the loss to make the gradients agree.
