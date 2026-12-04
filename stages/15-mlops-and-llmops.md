# Stage 15: MLOps & LLMOps

Training a model or tuning a prompt once is the easy part. This stage covers what keeps a model service trustworthy week after week: recording what you tried, versioning what you shipped, watching what happens in production, and checking every change before it goes out. It builds on the service you wrote in stage 14 and prepares the deployment work of stage 16.

**Before you start:** Stage 5 (ML evaluation), stage 8 (LLM basics), stage 14 (a running API), and Git from stage 2.
**Rough effort:** about 3 to 5 weeks part-time (rough).

## Experiment tracking

**What it is.** Experiment tracking means recording, for every training run or prompt trial, the settings you used, the data version, the metrics you got and the output files. The record lets you compare runs later and reproduce the best one.

**Why it matters.** Without a record, "the version that worked last Tuesday" is a guess. Tracking also stops you from tuning against a metric you cannot find again.

**Do this.** Before using any tool, write a tracker yourself: a function that appends one JSON line per run with parameters and metrics, and a function that finds the best run. The next sections swap this for MLflow, and you will see what the tool adds.

```python
import json
import time
from pathlib import Path

def log_run(path, params, metrics):
    row = {"ts": time.time(), "params": params, "metrics": metrics}
    with Path(path).open("a") as f:
        f.write(json.dumps(row) + "\n")

def best_run(path, metric):
    rows = [json.loads(line) for line in Path(path).read_text().splitlines()]
    return max(rows, key=lambda r: r["metrics"][metric])

for lr in (0.1, 0.01, 0.001):
    acc = 0.8 + 0.05 * (lr == 0.01)  # stand-in for a real training run
    log_run("runs.jsonl", {"lr": lr}, {"acc": acc})
print(best_run("runs.jsonl", "acc")["params"])
```

**Tick it when** the script prints `{'lr': 0.01}` and you can name three things this tracker does not record that a real one should (code version, data version and the environment are good candidates).
**Read:** [Weights & Biases docs](https://docs.wandb.ai/), [Google, Rules of Machine Learning](https://developers.google.com/machine-learning/guides/rules-of-ml)

## Model versioning

**What it is.** Model versioning gives every trained model a unique, permanent identity, usually a version number plus a hash of the file, and links it to the metrics and data that produced it. A movable label such as "production" then points at one version.

**Why it matters.** When quality drops you need to answer "which model is serving right now, and what was it trained on?". Rolling back is only safe when the old version still exists and is identified exactly.

**Do this.** Build a tiny registry: a JSON file mapping a model name to a list of versions, each with a SHA-256 hash and metrics, plus an alias that points at one version. Register two dummy model files and move the alias to the newer one.

```python
import hashlib
import json
from pathlib import Path

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def register(registry, name, model_path, metrics):
    reg = Path(registry)
    data = json.loads(reg.read_text()) if reg.exists() else {"models": {}, "aliases": {}}
    versions = data["models"].setdefault(name, [])
    versions.append({"version": len(versions) + 1,
                     "sha256": sha256(model_path), "metrics": metrics})
    reg.write_text(json.dumps(data, indent=2))
    return versions[-1]["version"]

def set_alias(registry, name, alias, version):
    reg = Path(registry)
    data = json.loads(reg.read_text())
    data["aliases"][f"{name}@{alias}"] = version
    reg.write_text(json.dumps(data, indent=2))
```

**Tick it when** `registry.json` shows two versions with different hashes and an alias `ranker@production` pointing at version 2, and moving it back to 1 is one line of code.
**Read:** [MLflow Model Registry docs](https://mlflow.org/docs/latest/model-registry.html)

## MLflow

**What it is.** MLflow is an open-source platform for the machine learning lifecycle. Its tracking part records parameters, metrics and files per run and shows them in a web interface. Its registry part stores named model versions with aliases.

**Why it matters.** MLflow is widely used, so you will meet it at work. It replaces your hand-made JSON files with a shared, searchable record, and it works for prompt experiments as well as classic training.

**Do this.** Install `mlflow`, log three runs of an experiment, and open the UI with `mlflow ui`. Sort the runs by metric and compare two of them side by side.

```python
import json
import mlflow

def evaluate(chunk_size):  # replace with your real evaluation
    return 0.5 + chunk_size / 4000

mlflow.set_experiment("rag-eval")
for chunk_size in (200, 400, 800):
    with mlflow.start_run(run_name=f"chunk-{chunk_size}"):
        score = evaluate(chunk_size)
        mlflow.log_param("chunk_size", chunk_size)
        mlflow.log_metric("recall_at_5", score)
        with open("result.json", "w") as f:
            json.dump({"chunk_size": chunk_size, "score": score}, f)
        mlflow.log_artifact("result.json")
```

Run `mlflow ui` in the same folder afterwards and open the address it prints.

**Tick it when** the UI lists three runs in the `rag-eval` experiment and the comparison view shows the metric for each chunk size.
**Read:** [MLflow tracking docs](https://mlflow.org/docs/latest/ml/tracking/)

## DVC

**What it is.** DVC (Data Version Control) lets Git track large files and datasets without storing them in Git. Git holds a small pointer file, and the real data goes to a separate storage location that DVC pushes to and pulls from.

**Why it matters.** Models depend on data, and Git alone cannot hold gigabytes of it. DVC ties a data version to a code commit, so you can rebuild exactly what you trained on.

**Do this.** In a scratch Git repo, track a CSV file with DVC and push it to a local folder acting as remote storage. Change the file, commit the new version, then go back to the old commit and restore the old data.

```bash
git init && dvc init
dvc add data/train.csv
git add data/train.csv.dvc data/.gitignore .dvc
git commit -m "track training data"
dvc remote add -d storage /tmp/dvc-storage
dvc push
# change data/train.csv, then:
dvc add data/train.csv && git add data/train.csv.dvc && git commit -m "new data"
git checkout HEAD~1 -- data/train.csv.dvc && dvc checkout
```

**Tick it when** after the last command `data/train.csv` has its old contents again and Git history shows only small `.dvc` files.
**Read:** [DVC get started](https://dvc.org/doc/start)

## Model monitoring

**What it is.** Model monitoring watches a live model for signs that it is getting worse. Inputs may drift away from what the model was trained on, outputs may shift, and quality metrics may fall once labels or user feedback arrive.

**Why it matters.** Models fail quietly. The service stays up and returns answers while the world changes underneath it, so you only find out when a user complains unless you measure.

**Do this.** Write a drift score for one numeric feature, the Population Stability Index (PSI). Bin the training values, count how recent values fall into the same bins, and sum the weighted log ratios. Test it on two samples from the same distribution and on one shifted sample.

```python
import numpy as np

def psi(expected, actual, bins=10):
    edges = np.quantile(expected, np.linspace(0, 1, bins + 1))
    edges[0], edges[-1] = -np.inf, np.inf
    e = np.histogram(expected, edges)[0] / len(expected)
    a = np.histogram(actual, edges)[0] / len(actual)
    e, a = np.clip(e, 1e-6, None), np.clip(a, 1e-6, None)
    return float(np.sum((a - e) * np.log(a / e)))

rng = np.random.default_rng(0)
train = rng.normal(0, 1, 5000)
print(psi(train, rng.normal(0, 1, 5000)))      # near 0
print(psi(train, rng.normal(0.5, 1.2, 5000)))  # clearly larger
```

**Tick it when** the same-distribution score is close to zero, the shifted one is clearly larger, and you can say why cut-offs like 0.1 and 0.25 are rules of thumb that you should check on your own data.
**Read:** [Evidently docs](https://docs.evidentlyai.com/), [Prometheus overview](https://prometheus.io/docs/introduction/overview/)

## CI/CD pipelines

**What it is.** Continuous integration (CI) runs your tests automatically on every change. Continuous delivery (CD) then builds and releases the passing change. For ML, the pipeline can also run an evaluation and refuse to ship when quality drops.

**Why it matters.** Prompt edits, new data and library upgrades all change behaviour. An automatic gate catches a regression before users do, and it does not depend on anyone remembering to test.

**Do this.** Add a GitHub Actions workflow to your stage 14 repo that installs dependencies and runs `pytest`. Then add a second step that runs an evaluation script on a small fixed test set and exits with a non-zero code if the score is below a threshold. Push a deliberately bad change and watch the check fail.

```yaml
# .github/workflows/ci.yml
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r requirements.txt
      - run: pytest
      - run: python eval_gate.py --min-score 0.80
```

Check the README of each action for its current major version before you copy these tags.

**Tick it when** a good commit shows a green check, and a commit that lowers the evaluation score shows a red one.
**Read:** [GitHub Actions docs](https://docs.github.com/en/actions), [Google Cloud, MLOps pipelines](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning)

## Model evaluation

**What it is.** Stage 5 covered metrics and test sets; this section is about judging a model once it is live. Offline evaluation scores a model on a fixed test set before release. Online evaluation uses real traffic after release, through user feedback, A/B tests or sampled human review. An LLM-as-judge is a second model that grades outputs against a rubric. A regression suite is a fixed set of cases you rerun on every change.

**Why it matters.** Offline scores are repeatable but can miss what users really ask. Online signals are real but slow and noisy. LLM judges are cheap but biased: the MT-Bench study found they favour the first answer shown, longer answers and answers from their own model family. Check judge scores against human labels before you trust them.

**Do this.** Build a regression check. Take two lists of pass or fail results for the same cases, one from the old prompt and one from the new, and compute a bootstrap confidence interval on the difference. Block the change only when the whole interval is below zero.

```python
import numpy as np

def pass_rate_diff_ci(old, new, n_boot=2000, seed=0):
    old, new = np.asarray(old), np.asarray(new)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(old), size=(n_boot, len(old)))
    diffs = new[idx].mean(axis=1) - old[idx].mean(axis=1)
    return new.mean() - old.mean(), *np.percentile(diffs, [2.5, 97.5])

rng = np.random.default_rng(1)
old = (rng.random(200) < 0.80).astype(int)
new = old.copy()
new[rng.choice(200, 12, replace=False)] = 0  # new prompt breaks 12 cases
diff, lo, hi = pass_rate_diff_ci(old, new)
print(f"diff={diff:.3f} ci=({lo:.3f}, {hi:.3f})", "BLOCK" if hi < 0 else "ok")
```

**Tick it when** the script prints BLOCK for the broken change and `ok` when you break only one or two cases, and you can list the three judge biases above.
**Read:** [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685), [Google, Rules of Machine Learning](https://developers.google.com/machine-learning/guides/rules-of-ml)

## Observability

**What it is.** Observability is being able to see what your system did from the data it emits: logs, metrics and traces. A trace follows one request through every step, each step being a span with a start time, duration and attributes. OpenTelemetry is the open standard for producing this data.

**Why it matters.** An LLM request passes through retrieval, a prompt build, a model call and post-processing. When an answer is slow or wrong, a trace shows which step caused it and what went into it.

**Do this.** Install `opentelemetry-sdk`, wrap the steps of your stage 14 `/search` handler in spans, and print them to the console. Add attributes such as `top_k` and the number of chunks returned.

```python
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import ConsoleSpanExporter, SimpleSpanProcessor

provider = TracerProvider()
provider.add_span_processor(SimpleSpanProcessor(ConsoleSpanExporter()))
trace.set_tracer_provider(provider)
tracer = trace.get_tracer("rag-service")

with tracer.start_as_current_span("handle_query") as root:
    with tracer.start_as_current_span("retrieve") as span:
        span.set_attribute("top_k", 5)
    with tracer.start_as_current_span("generate") as span:
        span.set_attribute("prompt_chars", 1200)
```

**Tick it when** the console shows a `handle_query` span with `retrieve` and `generate` nested under it, each with a duration and its attributes.
**Read:** [OpenTelemetry documentation](https://opentelemetry.io/docs/)

## Stage project

Add a quality gate and a record to your stage 14 service (one to two days).

1. Create a fixed regression set of 30 to 50 questions with expected answers or expected source ids, stored in a JSONL file and tracked with DVC.
2. Write `eval_gate.py`. It runs the service on the set, scores each case pass or fail, logs the run to MLflow with the prompt version and chunk size as parameters, and exits non-zero below a threshold.
3. Put the gate in a GitHub Actions workflow and show one failing and one passing run.
4. Add OpenTelemetry spans to the request path, and log a drift score (PSI) for query length on every hundred requests.
5. Register the passing configuration in the MLflow registry with a `production` alias.

Done when a change that lowers the pass rate fails the pipeline, the MLflow UI shows the history of your runs, and a trace of one request shows each stage with timings.
