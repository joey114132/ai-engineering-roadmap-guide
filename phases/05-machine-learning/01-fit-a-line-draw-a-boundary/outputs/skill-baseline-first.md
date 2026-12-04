---
name: baseline-first
description: Use when a model's score is reported, to check that it beats a dumb baseline and that the threshold fits the task.
---
# Baseline first
1. Compute the dumb baseline: the mean for regression, the common class for classification.
2. Report the model score next to the baseline score, never alone.
3. For classification, state which mistake costs more and read recall and accuracy at more than one threshold.
4. Fit with gradient descent only if the error falls every step. If it grows, lower the learning rate.
5. Where an exact solution exists, compare the learned values against it.
Return the baseline, the model score, the threshold choice and whether the gap is large enough to matter.
