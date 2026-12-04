---
name: base-rate-check
description: Use when someone reports a test, filter, detector or alert result and you must say what a positive means, especially when the thing it looks for is rare.
---

# Base rate check

1. Write down three numbers: how common the thing is (base rate), how often the test catches it, and how often it flags something that is not it.
2. Picture 10,000 cases and count: caught real ones and wrongly flagged ones. The flagged pile is those two added together.
3. The chance that a flag is real is real flags divided by all flags. Cross-check it with `P = prior * tpr / (prior * tpr + (1 - prior) * fpr)`.
4. If the thing is rare, expect most flags to be wrong unless the false-flag rate is far below the base rate.

Return the three input numbers, the counts, and the resulting share. Never quote a catch rate alone as the chance that a flag is right.
