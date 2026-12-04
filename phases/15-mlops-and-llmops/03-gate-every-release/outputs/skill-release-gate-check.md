---
name: release-gate-check
description: Use when setting up or reviewing the check that decides whether a new model or prompt may be released, or when a release made the average better but hurt some users.
---

# Release gate check

1. Find the golden set. It must be fixed, versioned, labelled, and never used for training or tuning.
2. Find the baseline: the model in production, scored on the same set in the same run.
3. List the slices that matter to users, such as rare inputs, languages or customer groups. Each needs its own floor against the baseline.
4. Check the tolerances. Say how many examples one flip moves in each slice, and whether the tolerance is wider than noise.
5. Check that the pipeline blocks on a non-zero exit code, and that no path deploys without running the gate.
6. For free-text outputs, check that any model used as a judge is itself checked against human labels.

Return the missing slices, the tolerance per slice with its example count, and any path around the gate. Never lower a tolerance to let a candidate through.
