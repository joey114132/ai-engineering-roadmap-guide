# 레슨 05/02: numpy 로 만든 k-means 군집화(반복 기록, 팔꿈치 곡선)와 PCA 설명 분산
import numpy as np


def make_groups(n: int = 30, seed: int = 0):
    rng = np.random.default_rng(seed)
    centres = np.array([[-3.0, -2.0], [0.0, 3.0], [3.5, -1.0]])
    return np.vstack([rng.normal(c, 0.8, (n, 2)) for c in centres]), np.repeat([0, 1, 2], n)


def make_plane(n: int = 90, seed: int = 2):  # 3 numbers per row, but almost flat: a thin tilted sheet
    rng = np.random.default_rng(seed)
    uv = rng.normal(0, [3.0, 1.5], (n, 2))
    return uv @ np.array([[1.0, 0.5, 0.0], [0.0, 1.0, 0.7]]) + rng.normal(0, 0.1, (n, 3))


def assign(X, c):
    return np.argmin(((X[:, None] - c[None]) ** 2).sum(-1), axis=1)


def inertia(X, c, lab) -> float:
    return float(((X - c[lab]) ** 2).sum())


def kmeans(X, k: int, seed: int = 0, rounds: int = 12):
    """Assign to the nearest centre, move each centre to its group mean. Returns (centres, labels, inertia) per round."""
    c = X[np.random.default_rng(seed).choice(len(X), k, replace=False)]
    hist = []
    for _ in range(rounds):
        lab = assign(X, c)
        hist.append((c.copy(), lab, inertia(X, c, lab)))
        c = np.array([X[lab == j].mean(0) if np.any(lab == j) else c[j] for j in range(k)])
    return hist


def purity(lab, true) -> float:
    return sum(np.bincount(true[lab == j]).max() for j in set(lab)) / len(lab)


def elbow(X, ks):
    return [min(kmeans(X, k, seed=s)[-1][2] for s in range(5)) for k in ks]


def pca(X, k: int):
    """Directions of largest spread, via SVD. Returns (k components, share of variance per component)."""
    _, s, vt = np.linalg.svd(X - X.mean(0), full_matrices=False)
    return vt[:k], s[:k] ** 2 / np.sum(s ** 2)


if __name__ == "__main__":
    X, true = make_groups()
    c, lab, inert = kmeans(X, 3)[-1]
    print("centres", c.round(1).tolist(), "inertia", round(inert, 1), "purity", purity(lab, true))
    print("elbow", [round(e) for e in elbow(X, range(1, 7))])
    print("pca share", pca(make_plane(), 3)[1].round(3))
