# Finding Groups

> Unsupervised learning: find structure in data that comes with no answers.

**Type:** Build   **Prerequisites:** Fit a Line, Draw a Boundary   **Time:** ~20 minutes

![Cover illustration for Finding Groups](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

Imagine a pile of unlabeled photos. Nobody tells you the categories, but you still sort them into piles that look alike. That is unsupervised learning: no answer key, only the shape of the data.

Two jobs come up most. One is grouping similar items. The other is squeezing many measurements into a few that keep the story.

## Key Terms

- **Clustering**: sorting items into groups by similarity, with no labels.
- **k-means**: drop k centres, assign points, move centres, repeat.
- **Inertia**: the total squared distance from points to their centre.
- **PCA**: finding the directions in which the data spreads most.
- **Explained variance**: the share of the spread one direction carries.

## The Problem

You have 90 points in 2 dimensions and no labels. How many groups are there, and can the algorithm find them? Separately, you have rows of 3 numbers that look almost flat. Can 2 numbers stand in for them?

## The Concept

k-means alternates two simple moves until nothing changes. Points join the nearest centre, then each centre jumps to the middle of its points.

[![Centres move from a random start to the middle of three clouds](../assets/clip.gif)](../assets/clip.mp4)

*Two centres start in one cloud. The total distance falls from 863 in round 1 to 105 in round 5 and stays there.*

![The k-means loop](../assets/diagram-kmeans-loop.png)

*The loop stops when no centre moves.*

![PCA squeezes a flat cloud into two directions](../assets/diagram-pca-flow.png)

*PCA keeps the longest directions and drops the thin one.*

![Elbow curve and PCA shares](../assets/fig-elbow-and-pca.png)

*The distance bends at 3 groups. Two directions hold 99.9% of the spread.*

<details><summary>The math (optional)</summary>

Inertia is the sum over points of the squared distance to the assigned centre. Each round can only lower it.

PCA centres the data and takes its singular value decomposition. The squared singular values, divided by their total, are the shares of variance.

</details>

## Build It

One k-means round: assign, then move.

```python
lab = assign(X, c)
c = np.array([X[lab == j].mean(0) for j in range(k)])
```

PCA is one SVD call.

```python
_, s, vt = np.linalg.svd(X - X.mean(0), full_matrices=False)
ratio = s ** 2 / np.sum(s ** 2)
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/05-machine-learning/02-finding-groups -q
python3 phases/05-machine-learning/02-finding-groups/code/main.py
```

## Use It

In practice you call `KMeans(n_clusters=3).fit(X)` and `PCA(n_components=2).fit(X)` from scikit-learn. Compare its centres with `kmeans()`.

Sources: [scikit-learn clustering](https://scikit-learn.org/stable/modules/clustering.html).

## Ship It

`outputs/skill-pick-k-and-check.md` checks the number of groups before trusting them.

## Exercises

1. Run `kmeans` with `seed=3` and `seed=0`. Why do the early rounds differ but the end match?
2. Make the clouds overlap and watch the elbow flatten.
3. Raise the noise in `make_plane` from 0.1 to 1.0 and read the third share.
