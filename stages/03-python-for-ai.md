# Stage 03: Python for AI

This stage covers the handful of Python libraries that almost every AI project touches: NumPy for arrays, pandas for tables, Matplotlib for plots, scikit-learn for classic models, Jupyter for exploration and a web API for serving results. It builds on the Python and SQL habits from stage 02. It feeds stage 04, where you gather and clean real data, and stage 05, where scikit-learn does most of the work.

**Before you start:** stage 02 (Python, a virtual environment) and the vectors and matrices from stage 01.
**Rough effort:** about 2 to 4 weeks part-time (rough).

## NumPy

**What it is.** NumPy provides the `ndarray`, a fixed-type grid of numbers stored compactly in memory. Operations apply to whole arrays at once (vectorisation), and broadcasting lets arrays of different shapes combine by stretching size-1 axes.
**Why it matters.** PyTorch tensors, pandas columns and scikit-learn inputs all follow NumPy's conventions. Shape errors are the most common bug in model code, and fluency here removes most of them.
**Do this.** Standardise the columns of a matrix using broadcasting. Then compute all pairwise distances between 500 points with no Python loop.

```python
import numpy as np
rng = np.random.default_rng(0)
X = rng.normal(loc=5.0, scale=3.0, size=(500, 3))
Xn = (X - X.mean(axis=0)) / X.std(axis=0)
print(Xn.mean(axis=0).round(6), Xn.std(axis=0).round(6))
D = np.sqrt(((X[:, None, :] - X[None, :, :]) ** 2).sum(axis=-1))
print(D.shape, D[0, 0], np.allclose(D, D.T))
```

**Tick it when** the means print as zeros, the standard deviations as ones, and `D` is a symmetric 500 by 500 matrix with a zero diagonal. You can say what shape `X[:, None, :] - X[None, :, :]` has and why.
**Read:** [NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html) and [Broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html).

## Pandas

**What it is.** pandas gives you the `DataFrame`, a table with labelled columns and an index. You filter rows, add columns, group and aggregate, join tables and reshape them. It reads and writes CSV, Parquet and SQL.
**Why it matters.** Real datasets arrive as tables with missing values and mixed types. Most of the time you spend before training goes through pandas.
**Do this.** Rebuild the experiment-runs table from stage 02 as a DataFrame. Compute mean accuracy per model, then pivot it into a model-by-dataset grid.

```python
import pandas as pd
df = pd.DataFrame({
    "model": list("aabbc"),
    "dataset": list("xyxyx"),
    "acc": [0.81, 0.75, 0.86, 0.79, 0.83],
})
print(df.groupby("model")["acc"].agg(["mean", "count"]))
print(df.pivot(index="model", columns="dataset", values="acc"))
print(df.sort_values("acc", ascending=False).head(2))
```

**Tick it when** the pivot shows `NaN` for model `c` on dataset `y` and you can explain what that missing cell means for any mean you compute.
**Read:** [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html) and [Group by](https://pandas.pydata.org/docs/user_guide/groupby.html).

## Matplotlib

**What it is.** Matplotlib draws charts. You create a figure and axes, plot data onto the axes, label them and save the file. Everything else, such as seaborn or pandas' `.plot()`, sits on top of it.
**Why it matters.** A loss curve, a confusion matrix or a histogram of errors often shows a bug that numbers hide. Plots are also how you communicate results to teammates.
**Do this.** Plot a made-up training and validation loss curve with labelled axes and a legend, and save it as a PNG. The `Agg` backend lets it run on a server with no display.

```python
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
epochs = np.arange(1, 31)
train = np.exp(-epochs / 8)
val = train + 0.02 * np.sqrt(epochs)
fig, ax = plt.subplots(figsize=(6, 3.5))
ax.plot(epochs, train, label="train")
ax.plot(epochs, val, label="validation")
ax.set_xlabel("epoch")
ax.set_ylabel("loss")
ax.legend()
fig.tight_layout()
fig.savefig("loss.png", dpi=150)
```

**Tick it when** `loss.png` opens and a stranger could tell what each axis and line means without asking you.
**Read:** [Matplotlib quick start guide](https://matplotlib.org/stable/users/explain/quick_start.html).

## Scikit-learn

**What it is.** scikit-learn is a library of classic machine-learning models with one shared interface: `fit` to learn, `predict` to apply, `score` to evaluate. A `Pipeline` chains preprocessing and a model into one object that behaves like a single model.
**Why it matters.** It is the fastest way to get a trustworthy baseline, and its conventions (`fit`, `transform`, cross-validation) show up in nearly every other ML library.
**Do this.** Build a pipeline of a scaler and logistic regression on the bundled iris data. Report a held-out score and a five-fold cross-validation score.

```python
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_iris(return_X_y=True)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)
clf = make_pipeline(StandardScaler(), LogisticRegression(max_iter=200))
clf.fit(Xtr, ytr)
print(clf.score(Xte, yte))
print(cross_val_score(clf, X, y, cv=5).mean())
```

**Tick it when** both scores print and you can explain why the scaler is inside the pipeline rather than applied to all the data first.
**Read:** [scikit-learn getting started](https://scikit-learn.org/stable/getting_started.html) and [Pipelines and composite estimators](https://scikit-learn.org/stable/modules/compose.html).

## Jupyter Notebook

**What it is.** A Jupyter notebook is a document made of code cells, text cells and their outputs, run by a kernel that keeps variables in memory between cells. JupyterLab is the browser interface for opening and editing notebooks.
**Why it matters.** Exploration is quicker when you can run a cell, look at the plot and tweak it. The danger is hidden state, because cells can be run out of order and leave a notebook that no longer reproduces.
**Do this.** Install JupyterLab in your project's virtual environment and write a notebook that loads a dataset, plots one column and times a function. Then restart the kernel and run all cells top to bottom.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install jupyterlab numpy matplotlib
jupyter lab
```

In a cell, `%timeit np.linalg.inv(np.random.rand(200, 200))` times a call.

**Tick it when** "Restart Kernel and Run All Cells" finishes with no errors and gives the same outputs as before.
**Read:** [JupyterLab documentation](https://jupyterlab.readthedocs.io/en/stable/) and [the Jupyter project docs](https://docs.jupyter.org/en/latest/).

## Python APIs

**What it is.** An API (application programming interface) over HTTP lets one program ask another for data or work. You call APIs with the `requests` library, and you can expose your own functions with a web framework such as FastAPI. Requests and responses are usually JSON.
**Why it matters.** A model is only useful to others once something can call it. Most AI products are an HTTP service around a model, and most of the data you collect comes from someone else's API.
**Do this.** Write a one-endpoint FastAPI service in `main.py`, start it with `fastapi dev main.py`, and call it from a second script.

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    text: str

@app.post("/length")
def length(item: Item):
    return {"chars": len(item.text), "words": len(item.text.split())}
```

Install it with `pip install "fastapi[standard]" requests`. The client is:

```python
import requests
r = requests.post("http://127.0.0.1:8000/length", json={"text": "hello api world"}, timeout=10)
r.raise_for_status()
print(r.json())
```

**Tick it when** the client prints `{'chars': 15, 'words': 3}` and sending a body without `text` returns a 422 error.
**Read:** [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/) and [Requests documentation](https://requests.readthedocs.io/en/latest/).

## Stage project

Explore a dataset, train a model and serve it.

1. In a notebook, load `sklearn.datasets.load_breast_cancer(as_frame=True)` into pandas. Show the class balance and summary statistics, and plot two feature histograms with Matplotlib.
2. Build a scikit-learn pipeline (scaler plus logistic regression). Report a held-out score and a five-fold cross-validation score.
3. Save the fitted pipeline with `joblib.dump`.
4. Write a FastAPI app that loads it and exposes `POST /predict`, taking a list of 30 numbers and returning the predicted class and its probability.
5. Call the endpoint from a short `requests` script and print the answer for three rows from the dataset.

Done when the notebook runs top to bottom after a kernel restart, and the script's three predictions match `pipeline.predict` run directly on the same rows.
