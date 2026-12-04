# 레슨 03/01: 브로드캐스팅 규칙과 열 표준화를 직접 만들고 반복문 버전과 비교해 한 번에 계산하는 배열의 힘을 확인한다
import math

import numpy as np

# six emails: [length in words, number of links]
X = np.array([[120, 1], [125, 9], [190, 1], [300, 4], [360, 6], [450, 7]], dtype=float)


def broadcast_shape(a: tuple, b: tuple) -> tuple:
    """Line the shapes up from the right. Each pair of sizes must be equal or one of them 1; a 1 is stretched."""
    out = []
    for i in range(1, max(len(a), len(b)) + 1):
        x = a[-i] if i <= len(a) else 1
        y = b[-i] if i <= len(b) else 1
        if x != y and 1 not in (x, y):
            raise ValueError(f"cannot broadcast {a} with {b}: {x} against {y}")
        out.append(max(x, y))
    return tuple(reversed(out))


def standardize(X: np.ndarray) -> np.ndarray:
    """Give each column mean 0 and spread 1. The (2,) mean is stretched down every row, not copied."""
    return (X - X.mean(axis=0)) / X.std(axis=0)


def standardize_loop(rows: list[list[float]]) -> list[list[float]]:
    """The same thing with Python loops: three passes over every number."""
    n, k = len(rows), len(rows[0])
    mean = [sum(r[j] for r in rows) / n for j in range(k)]
    std = [math.sqrt(sum((r[j] - mean[j]) ** 2 for r in rows) / n) for j in range(k)]
    return [[(r[j] - mean[j]) / std[j] for j in range(k)] for r in rows]


def loop_steps(X: np.ndarray) -> int:
    return 3 * X.size


def pairwise(X: np.ndarray) -> np.ndarray:
    """All distances at once: (n,1,k) minus (1,n,k) stretches to (n,n,k)."""
    return np.sqrt(((X[:, None, :] - X[None, :, :]) ** 2).sum(axis=2))


def nearest(X: np.ndarray, i: int) -> int:
    """The row closest to row i, other than i."""
    d = pairwise(X)[i].copy()
    d[i] = np.inf
    return int(d.argmin())


if __name__ == "__main__":
    print("shapes (6, 2) and (2,) give", broadcast_shape((6, 2), (2,)))
    print("nearest to email 0, raw:", nearest(X, 0), " standardized:", nearest(standardize(X), 0))
