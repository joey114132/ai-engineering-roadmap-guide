# Fit a Line, Draw a Boundary

> Supervised learning in two flavors: predict a number with a line, or pick a category with a boundary.

**Type:** Build   **Prerequisites:** Vectors and Matrices, Derivatives and Gradients   **Time:** ~20 minutes

![Cover illustration for Fit a Line, Draw a Boundary](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A teacher shows past exam scores next to hours studied. You spot the pattern, then guess a new student's score. That is supervised learning: examples that come with right answers.

For a number, draw a line through the points. For a category, draw a boundary between groups. Either way, start with a guess and nudge it until the mistakes shrink.

## Key Terms

- **Regression**: predicting a number, such as a score.
- **Classification**: predicting a category, such as pass or fail.
- **Gradient descent**: nudging the rule a little downhill on the error, again and again.
- **Baseline**: a dumb guess a real model must beat, such as always saying the average.
- **Recall**: of all true class 1 rows, the share the model finds.

## The Problem

You have 30 students with scaled study time and a score, and 80 points that belong to two groups. Can a rule beat the dumb baseline on both?

## The Concept

Both models are a weighted sum of the inputs. Regression reads the sum as the answer. Classification squeezes it through a sigmoid into a probability and cuts at a threshold.

[![A line and a boundary settle as gradient descent runs](../assets/clip.gif)](../assets/clip.mp4)

*Top: the line settles from error 1.79 to 0.14. Bottom: the boundary reaches accuracy 0.96 against 0.50 for guessing.*

![Regression gives a number and classification gives a category](../assets/diagram-two-answers.gif)

*One learned rule can answer with a number or a category.*

![Guess, measure, nudge, repeat](../assets/diagram-fit-by-steps.gif)

*Each pass measures the error, nudges the rule, and checks the baseline.*

![The fitted line and the effect of the threshold](../assets/fig-line-and-threshold.gif)

*The line cuts the error 12 times. A lower threshold raises recall but can lower accuracy.*

<details><summary>The math (optional)</summary>

The line is y = wx + b. Its error is the mean of (wx + b - y)^2, and each step moves w and b against that error's slope.

The classifier turns a score z into a probability p = 1 / (1 + e^-z). A point on the boundary has z = 0, so p = 0.5.

</details>

## Build It

Gradient descent on the squared error, then the exact answer to check it.

```python
r = w * x + b - y
w, b = w - lr * 2 * np.mean(r * x), b - lr * 2 * np.mean(r)
```

The logistic version uses the same loop with a sigmoid.

```python
p = sigmoid(X @ w + b)
w, b = w - lr * X.T @ (p - y) / len(y), b - lr * np.mean(p - y)
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/05-machine-learning/01-fit-a-line-draw-a-boundary -q
python3 phases/05-machine-learning/01-fit-a-line-draw-a-boundary/code/main.py
```

## Use It

In practice you call a library: `LinearRegression().fit(X, y)` or `LogisticRegression().fit(X, y)` from scikit-learn. Compare its coefficients with `fit_line_exact()`.

Sources: [scikit-learn linear models](https://scikit-learn.org/stable/modules/linear_model.html).

## Ship It

`outputs/skill-baseline-first.md` makes a model prove it beats a dumb baseline.

## Exercises

1. Raise `lr` to 5 and watch the error. Why does it grow instead of shrink?
2. Find the threshold where recall reaches 1.0, and read the accuracy there.
3. Add noise to the blobs and see where accuracy stops beating 0.50.
