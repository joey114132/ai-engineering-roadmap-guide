# Track and Version

> Log every training run and label each model by its exact bytes, so you can find and rebuild the best one.

**Type:** Build   **Prerequisites:** a training loop with gradient descent   **Time:** ~15 minutes

![Cover illustration for Track and Version](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

When you bake cakes and change the oven heat each time, remembering that the third one was best is not enough. Next week you cannot bake it again unless you wrote the heat next to each result.

Tracking is that notebook for model runs. Versioning is the label on each finished cake. The label is a fingerprint of the exact ingredients, so one changed pinch gives a new label.

## Key Terms

- **Run**: one training attempt with one set of settings.
- **Experiment tracking**: writing down, for every run, the settings, the data used and the scores it got.
- **Hash**: a short fingerprint computed from bytes. The same bytes always give the same hash, and any change gives another.
- **Model registry**: a list that gives each saved model a name and numbered versions.
- **Reproducible**: giving the same result when you rerun it with the same settings and data.

## The Problem

On Monday you try six learning rates and keep the best. On Friday a teammate asks which setting won and which data it used. Without a record nobody can answer, and a model file replaced under the same name looks like the old one.

## The Concept

A model is only useful if you can say which run made it and rebuild it.

[![Six training runs drawn one after another, the best one turns orange](../assets/clip.gif)](../assets/clip.mp4)

*Six runs train one by one. The best loss so far updates, and the last run blows up.*

![Train, log, store, then pick the best run](../assets/diagram-run-log.gif)

*Each finished run appends one line, so the best run is a lookup.*

![Two weight files with different fingerprints become versions one and two](../assets/diagram-content-version.gif)

*Changing one letter changes the fingerprint, so a new version appears.*

![Loss curves and final losses for six learning rates](../assets/fig-sweep.gif)

*The log holds what the plot needs: lr 0.5 wins and lr 1.2 diverges.*

<details><summary>The math (optional)</summary>

The model is `y = w*x + b` with loss `mean((w*x + b - y)^2)`. Gradient descent is stable only when `lr` is below `2 / λmax`, where `λmax` is the largest curvature of the loss.

For this data `λmax` is 2.10, so the limit is 0.95. At lr 0.9 the loss falls from 4.89 to 0.014. At lr 1.2 it ends near 3e11.

</details>

## Build It

One line of JSON per run, and the best run is a minimum over the lines.

```python
def log_run(path, params, metrics, data):
    with Path(path).open("a") as f:
        f.write(json.dumps({"params": params, "metrics": metrics, "data": data}) + "\n")

def best_run(path, metric="loss"):
    return min(read_runs(path), key=lambda r: r["metrics"][metric])
```

A version is the hash of the bytes. Identical bytes are not a new version.

```python
def add(self, name, blob):
    versions = self.models.setdefault(name, [])
    h = digest(blob)
    if h not in versions:
        versions.append(h)
    return versions.index(h) + 1
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/15-mlops-and-llmops/01-track-and-version -q
python3 phases/15-mlops-and-llmops/01-track-and-version/code/main.py
```

## Use It

MLflow tracking logs params and metrics per run, and DVC versions data and model files by hash. Compare their run list and file hashes with your `runs.jsonl` and `Registry`.

Sources: [MLflow tracking](https://mlflow.org/docs/latest/ml/tracking/), [DVC get started](https://dvc.org/doc/start).

## Ship It

`outputs/skill-run-log-check.md` audits a project for missing run records and unversioned model files.

## Exercises

1. Call `train(**params)` with a logged run's params and check that it gives the logged loss.
2. Change one number in `make_data` and confirm the data hash in the log changes.
3. Add `best_run(path, metric)` support for a metric where higher is better.
