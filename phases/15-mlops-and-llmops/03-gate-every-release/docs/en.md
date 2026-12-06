# Gate Every Release

> Score every new model against the one in production on the same examples, and block it when it gets worse anywhere that matters.

**Type:** Build   **Prerequisites:** accuracy and a train/test split   **Time:** ~15 minutes

![Cover illustration for Gate Every Release](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A school cafeteria tests a new cook before the old one leaves. Both make the same dishes, and a teacher scores all of them and the allergy-free ones separately. A cook with a higher average who ruins the allergy-free dishes is turned away, because the students who depend on those dishes would be hurt.

A release gate is that taste test, run by the computer before every deploy.

## Key Terms

- **Golden set**: a fixed set of labelled examples used to score every model the same way.
- **Baseline**: the model now in production, which every candidate must match or beat.
- **Slice**: a group of examples that share a trait, such as rare inputs, scored on its own.
- **Release gate**: a check that blocks a release when a candidate scores worse than the baseline.
- **CI**: a server that runs checks automatically whenever the code or model changes.

## The Problem

A new model averages better than the old one, so you deploy it on Friday. The few rare inputs it now gets wrong are the ones that matter most to some users. The average hid it, and nobody looked at the rare slice before the release.

## The Concept

A gate turns "looks better" into a rule that runs before every deploy.

[![Three candidates are scored on three bar groups against baseline lines and get PASS or BLOCKED](../assets/clip.gif)](../assets/clip.mp4)

*Three candidates are scored in turn. A bar below its baseline line turns orange, and the candidate is blocked.*

![A candidate and the golden set reach the gate, which passes or blocks](../assets/diagram-release-gate.gif)

*The gate returns an exit code, so CI can stop the deploy.*

![A higher overall score beside a rare-slice score that fell](../assets/diagram-average-hides-slice.gif)

*Overall went up while the rare slice fell from 0.738 to 0.625.*

![Accuracy of the baseline and three candidates, overall and by slice](../assets/fig-scores-by-group.gif)

*Only the green candidate holds up in every group.*

<details><summary>The math (optional)</summary>

The golden set has 400 examples, 80 of them rare. One example moves the overall score by 0.0025 and the rare score by 0.0125. The gate allows a drop of 0.01 overall and 0.03 per slice, so a single flipped example never blocks.

The majority-tuned candidate fixes 40 examples and breaks 37, so overall rises by 3 / 400.

</details>

## Build It

The gate compares the same rows for the baseline and the candidate, then lists every rule it breaks.

```python
def gate(base, cand, rows, tol=0.01, slice_tol=0.03):
    b, c = scores(base, rows), scores(cand, rows)
    fails = []
    if c["overall"] < b["overall"] - tol:
        fails.append(f"overall {c['overall']:.3f} is below baseline {b['overall']:.3f}")
    return fails + [f"{s} is below baseline" for s in SLICES if c[s] < b[s] - slice_tol]
```

CI only needs an exit code. Zero lets the pipeline go on.

```python
def run_ci(base, cand, rows):
    fails = gate(base, cand, rows)
    print("PASS" if not fails else "BLOCKED: " + "; ".join(fails))
    return 1 if fails else 0
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/15-mlops-and-llmops/03-gate-every-release -q
python3 phases/15-mlops-and-llmops/03-gate-every-release/code/main.py
```

## Use It

A GitHub Actions workflow runs a script like `main.py` on every pull request, and a failing exit code stops the merge. Compare its job log with the `BLOCKED` line.

Sources: [GitHub Actions docs](https://docs.github.com/en/actions),
[Google Cloud, MLOps pipelines](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning).

## Ship It

`outputs/skill-release-gate-check.md` reviews a pipeline for missing baselines, slices and blocking rules.

## Exercises

1. Add a fourth candidate with cuts 0.4 and 1.0 and predict its verdict before running.
2. Set `slice_tol` to `0.15` and say which candidate now gets through.
3. Print which rows `flips` marks as broken for the majority-tuned candidate.
