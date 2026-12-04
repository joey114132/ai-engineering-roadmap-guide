---
name: honest-evaluation
description: Use when a model score or tuning result is reported, to check for leakage, peeking and an unsealed test set.
---
# Honest evaluation
1. Find the split. Test rows must be separated before any fitting, scaling or tuning.
2. Check every choice (settings, features, thresholds) was made on validation folds, never on the test rows.
3. Count how many times the test rows were scored. More than once means the score is inflated.
4. Compare the reported score with a dumb baseline and with a training score. A huge gap means overfitting.
5. When many models were tried, ask how much of the best score is luck from picking the best.
Return the leaks found, the honest number if one exists and what must be rerun.
