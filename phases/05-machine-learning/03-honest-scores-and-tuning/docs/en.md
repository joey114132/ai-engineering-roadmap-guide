# Honest Scores and Tuning

> Score a model on rows it never touched, and tune its settings without peeking at the final exam.

**Type:** Build   **Prerequisites:** Fit a Line, Draw a Boundary   **Time:** ~20 minutes

![Cover illustration for Honest Scores and Tuning](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A student who sees the exam questions in advance can score full marks without learning anything. A model is the same: its score on rows it trained on tells you little.

So keep some rows locked away. Tune on the rest, and open the locked rows once at the end for the score you report.

## Key Terms

- **Overfitting**: fitting the training rows so tightly that new rows do worse.
- **Validation set**: rows used to compare settings, never to fit.
- **Cross-validation**: rotating which slice is held out, then averaging the scores.
- **Hyperparameter**: a setting you choose before fitting, such as polynomial degree.
- **Test set**: rows sealed until one final score.

## The Problem

You have 60 noisy points. A polynomial of higher degree always matches the training points better. Which degree should you trust, and what score can you honestly report?

## The Concept

Split first: 30 development rows and 30 sealed test rows. Inside the development rows, 5-fold cross-validation scores each degree on slices the fit did not see.

[![Higher degrees hug the points while validation error turns upward](../assets/clip.gif)](../assets/clip.mp4)

*From degree 1 to 9 the training error flattens near 0.08 while validation error bottoms out at degree 4 and then climbs to 120.*

![Development rows and sealed test rows](../assets/diagram-split-plan.gif)

*The test rows are opened once.*

![Try a degree, score it on held-out folds, keep the best](../assets/diagram-tuning-loop.gif)

*Every degree gets the same five-fold test.*

![Training and validation error by degree, and the peeking effect](../assets/fig-validation-and-peeking.gif)

*The best of 300 random guessers scores 0.80 on the rows used to pick it, but only 0.50 on fresh rows.*

<details><summary>The math (optional)</summary>

For 5 folds, each row is held out exactly once. The cross-validated error is the mean of the 5 held-out mean squared errors.

Among 300 coin-flip guessers on 20 labels, the best one scores well above 0.5 by luck alone. Choosing a winner on a set and reporting on that same set inflates the score.

</details>

## Build It

Cross-validation is a loop over held-out slices.

```python
for val in folds(len(x), k):
    tr = np.setdiff1d(np.arange(len(x)), val)
    errs.append(mse(fit(x[tr], y[tr], d), x[val], y[val]))
```

Pick on the development rows, then score the sealed rows once.

```python
d = pick(xd, yd)
print(mse(fit(xd, yd, d), xt, yt))
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/05-machine-learning/03-honest-scores-and-tuning -q
python3 phases/05-machine-learning/03-honest-scores-and-tuning/code/main.py
```

## Use It

In practice you call `cross_val_score` and `GridSearchCV` from scikit-learn. Check that its best degree matches `pick()` on the same rows.

Sources: [scikit-learn cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html).

## Ship It

`outputs/skill-honest-evaluation.md` audits an evaluation for leaks and peeking.

## Exercises

1. Change `k` to 3 and see whether the picked degree moves.
2. Score the sealed rows for degrees 1 to 9 and compare with the validation curve.
3. Raise `n_models` in `peeking_gap` to 3000. Does the chosen-rows score rise?
