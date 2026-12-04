---
name: learning-rate-check
description: Use when a training loss rises, oscillates or barely moves, or when you must choose a learning rate for a new model.
---

# Learning rate check

1. Read the loss at every step, not only at the end. A loss that grows or flips sign each step overshoots; a loss that falls very slowly steps too short.
2. For a quadratic-like loss, the safe limit is `2 / c`, where c is the steepest curvature. Estimate c from how fast the loss changes along the sharpest setting. Stay well under the limit, for example half.
3. Check the slope before trusting a hand-written gradient: compare it with nudging each setting up and down by about 1e-5. Mismatches are bugs in the gradient, not the rate.
4. Change one thing at a time. Halve or double lr and rerun a few dozen steps.

Return the loss trend, the lr you tried, the limit you estimated, and the next lr to try. Never raise the learning rate to fix a rising loss.
