# Stage 01: Mathematics & foundations

This stage gives you the small amount of mathematics that every later stage quietly assumes: vectors and matrices, derivatives, probability, optimization and counting. You are not trying to become a mathematician. You are trying to read a training loop and know why each line is there. It comes first because stage 02 and stage 03 turn these ideas into code, and stage 05 is mostly these ideas wearing a library's API.

**Before you start:** high-school algebra and a working Python install. Everything here runs with NumPy and the standard library.
**Rough effort:** about 4 to 8 weeks part-time (rough; skip ahead if you already remember your university maths).

## Linear algebra

**What it is.** Linear algebra is the maths of vectors (lists of numbers) and matrices (grids of numbers) and the operations that combine them. A matrix multiplies a vector to rotate, stretch or project it. The singular value decomposition (SVD) splits any matrix into rotations and stretches, and it is the cleanest way to see what a matrix does.
**Why it matters.** Every layer of a neural network is a matrix multiply, embeddings are vectors, and PCA and low-rank adapters are SVD in disguise. If shapes confuse you, nothing downstream will feel solid.
**Do this.** Take a random matrix, compute its SVD, rebuild it, then keep only the top two singular values and measure the error. Compare it with the formula for the dropped values.

```python
import numpy as np
rng = np.random.default_rng(0)
A = rng.normal(size=(6, 5))
U, s, Vt = np.linalg.svd(A, full_matrices=False)
print(np.allclose(A, U @ np.diag(s) @ Vt))
k = 2
Ak = U[:, :k] @ np.diag(s[:k]) @ Vt[:k]
print(np.linalg.matrix_rank(Ak))
print(np.linalg.norm(A - Ak), np.sqrt((s[k:] ** 2).sum()))
```

**Tick it when** the last line prints two equal numbers and you can say in one sentence why they match.
**Read:** [Mathematics for Machine Learning, chapters 2 and 4](https://mml-book.github.io/) and [Deep Learning, chapter 2](https://www.deeplearningbook.org/contents/linear_algebra.html).

## Calculus

**What it is.** Calculus tells you how much an output changes when an input changes a little. The derivative handles one input, the gradient is the list of derivatives for many inputs, and the chain rule says how to multiply them through a stack of functions.
**Why it matters.** Training a model means following the gradient of a loss downhill. Backpropagation is the chain rule applied systematically, so a wrong gradient means a silently wrong model.
**Do this.** Write a function of three variables, derive its gradient by hand, and check it against a finite-difference estimate. This gradient check is the same test engineers use to debug custom layers.

```python
import numpy as np
W = np.array([1.0, 2.0, 3.0])
def f(w): return np.sum(W * w ** 2) + np.sin(w[0])
def grad(w):
    g = 2 * W * w
    g[0] += np.cos(w[0])
    return g
def num_grad(f, w, h=1e-6):
    g = np.zeros_like(w)
    for i in range(len(w)):
        e = np.zeros_like(w); e[i] = h
        g[i] = (f(w + e) - f(w - e)) / (2 * h)
    return g
w = np.array([0.5, -1.0, 2.0])
print(np.max(np.abs(grad(w) - num_grad(f, w))))
```

**Tick it when** the printed error is below 1e-6 and you can change `f` and redo the hand derivation.
**Read:** [Dive into Deep Learning, calculus](https://d2l.ai/chapter_preliminaries/calculus.html) and [automatic differentiation](https://d2l.ai/chapter_preliminaries/autograd.html).

## Probability & statistics

**What it is.** Probability describes uncertainty with numbers between 0 and 1. Statistics goes the other way: from noisy data back to estimates and error bars. Key ideas are conditional probability, Bayes' rule, expectation, variance and the central limit theorem, which says averages of many samples look roughly bell-shaped.
**Why it matters.** Loss functions are negative log-likelihoods, evaluation numbers are noisy estimates, and a model's outputs are often probabilities. You need to know when a 1% improvement is real.
**Do this.** Compute a Bayes' rule answer exactly, then check it by simulation. Then show the central limit theorem on a skewed distribution.

```python
import numpy as np
rng = np.random.default_rng(0)
p_d, sens, fpr = 0.01, 0.95, 0.05
exact = sens * p_d / (sens * p_d + fpr * (1 - p_d))
n = 1_000_000
sick = rng.random(n) < p_d
pos = np.where(sick, rng.random(n) < sens, rng.random(n) < fpr)
print(round(exact, 4), round(sick[pos].mean(), 4))
means = rng.exponential(1.0, size=(10_000, 50)).mean(axis=1)
print(means.mean(), means.std(), 1 / np.sqrt(50))
```

**Tick it when** the exact and simulated values agree to two decimals and you can explain why a positive test still means only about a 16% chance of disease.
**Read:** [Dive into Deep Learning, probability](https://d2l.ai/chapter_preliminaries/probability.html) and [Think Stats](https://greenteapress.com/wp/think-stats-2e/).

## Optimization

**What it is.** Optimization is the search for inputs that make a function as small as possible. Gradient descent repeats one move: step a little against the gradient. The step size (learning rate) decides whether you creep, converge or blow up.
**Why it matters.** Training every model in this guide is an optimization problem. Learning-rate mistakes are the most common reason a first training run fails.
**Do this.** Fit a linear model by gradient descent, compare with the closed-form least-squares answer, then raise the learning rate until it diverges.

```python
import numpy as np
rng = np.random.default_rng(0)
X = rng.normal(size=(200, 3))
y = X @ np.array([2.0, -1.0, 0.5]) + 0.1 * rng.normal(size=200)
def descend(lr, steps=200):
    w = np.zeros(3)
    for _ in range(steps):
        w -= lr * 2 / len(X) * X.T @ (X @ w - y)
    return w
print(descend(0.1).round(3), np.linalg.lstsq(X, y, rcond=None)[0].round(3))
print(np.abs(descend(1.5)).max())
```

**Tick it when** the two weight vectors match and the last number is huge, and you can explain why that learning rate failed.
**Read:** [Convex Optimization by Boyd and Vandenberghe](https://web.stanford.edu/~boyd/cvxbook/) and [Adam: A Method for Stochastic Optimization](https://arxiv.org/abs/1412.6980).

## Discrete mathematics

**What it is.** Discrete mathematics covers things you can count: sets, logic, combinations, graphs and recurrences. It is the mathematics of algorithms and of data that comes in separate pieces, such as tokens, nodes and edges.
**Why it matters.** Vocabulary sizes, search spaces, dependency graphs and complexity arguments all use it. It also sharpens the habit of proving a thing is true before you trust the code.
**Do this.** Compute the birthday paradox exactly, check a combination count against brute force, and write a breadth-first search on a small graph.

```python
from collections import deque
from itertools import combinations
from math import comb, prod
print(round(1 - prod((365 - i) / 365 for i in range(23)), 3))
print(comb(5, 2), len(list(combinations(range(5), 2))))
graph = {0: [1, 2], 1: [3], 2: [3], 3: [4], 4: []}
def bfs(graph, start):
    dist, queue = {start: 0}, deque([start])
    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                queue.append(v)
    return dist
print(bfs(graph, 0))
```

**Tick it when** the first line prints 0.507 and the BFS distances match what you get tracing the graph by hand.
**Read:** [Mathematics for Computer Science (MIT 6.042)](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf).

## Stage project

Fit one linear model four ways and put honest error bars on it.

1. Generate 500 synthetic points with a known weight vector and noise. Keep the true weights in a variable.
2. Solve it with the normal equations, with `np.linalg.lstsq`, and with an SVD pseudo-inverse. Print the three answers.
3. Solve it again with gradient descent. Plot loss against step count, and try three learning rates.
4. Resample the rows 1,000 times with replacement (a bootstrap), refit each time, and report a 95% interval for every weight.
5. Write five sentences covering which methods agreed, which learning rate failed, and whether the intervals contain the true weights.

Done when all four solutions agree to three decimals, the loss plot is saved, and every true weight lies inside its bootstrap interval.
