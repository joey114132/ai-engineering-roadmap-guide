# Chance and Counting

> Turn a question about chance into two counts, and see why a good test can still be wrong.

**Type:** Build   **Prerequisites:** high-school algebra   **Time:** ~15 minutes

![Cover illustration for Chance and Counting](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A probability is a count of the cases you want divided by a count of all the cases. A spam filter catches nearly all spam, so a flagged email looks like surely spam.

But most mail is good, and the filter flags a few good emails too. The flagged pile holds a few caught spam and many good ones. To judge one flagged email, count that pile.

## Key Terms

- **Probability**: how likely something is, from 0 (never) to 1 (always).
- **Outcome**: one way a trial can end, such as one roll of two dice.
- **Combination**: a way to choose k things out of n when order does not matter.
- **Base rate**: how common something is before any test, such as the share of mail that is spam.
- **Conditional probability**: the chance of one thing once you know another happened, such as spam given flagged.

## The Problem

A filter flags 99% of spam and 5% of good mail, and 2% of mail is spam. An email is flagged. How likely is it to be spam?

## The Concept

Many AI systems score or flag things, so you must know what a flag means when the thing is rare.

[![Running estimate of spam share among flagged mail settling](../assets/clip.gif)](../assets/clip.mp4)

*Each email is random, so the estimate wobbles first and then settles near the exact value.*

![Two dice counted to get one sixth](../assets/diagram-two-counts.png)

*Count the ways, count all outcomes, then divide.*

![Ten thousand emails split into flagged piles](../assets/diagram-flagged-pile.png)

*Flagged mail is mostly good mail, because good mail is far more common.*

![Flagged spam share against the base rate for two filters](../assets/fig-flagged-share.png)

*A rarer event makes a flag mean less, and a pickier filter makes it mean more.*

<details><summary>The math (optional)</summary>

Probability is `favorable / total`. Two dice have 36 outcomes and 6 sum to 7, so the chance is 1/6. Choosing k of n gives `comb(n, k) = n! / (k! (n - k)!)`, so `comb(5, 2) = 10` and `comb(10, 3) = 120`.

For 10,000 emails, 200 are spam and 198 of them are flagged. Of 9,800 good emails, 490 are flagged. So the flagged pile is 198 + 490 = 688 and the spam share is 198 / 688 = 0.2878. As a formula, `P(spam | flagged) = 0.02 × 0.99 / (0.02 × 0.99 + 0.98 × 0.05)`. If the filter flags only 0.5% of good mail, the share rises to 0.8016.

</details>

## Build It

`comb` multiplies the top of the fraction and divides by the bottom. `counts` pictures n emails, and `bayes` gives the same answer from probabilities.

```python
def bayes(prior, tpr, fpr):
    return prior * tpr / (prior * tpr + (1 - prior) * fpr)

def simulate(n, prior, tpr, fpr, seed=0):  # share of spam among flagged mail so far
    ...
```

`simulate` streams random emails with a seeded generator. A test checks that it settles within 0.03 of `bayes`.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/01-mathematics-and-foundations/03-chance-and-counting -q
python3 phases/01-mathematics-and-foundations/03-chance-and-counting/code/main.py
```

## Use It

`math.comb` and `random` do this in the standard library, and NumPy samples whole arrays at once. Compare `comb` with `math.comb`.

Sources: [Dive into Deep Learning, probability](https://d2l.ai/chapter_preliminaries/probability.html),
[Mathematics for Computer Science](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf).

## Ship It

`outputs/skill-base-rate-check.md` checks whether a claim about a test or alert accounts for how rare the event is.

## Exercises

1. Compute `bayes(0.5, 0.99, 0.05)` before running it. Say whether the flag means more or less.
2. Use `count_outcomes(3, ...)` to count the rolls of three dice that sum to 10.
3. Change `fpr` to 0.005 in `simulate` and compare its last value with `bayes`.
