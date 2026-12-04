# 레슨 05/03: numpy 로 만든 다항식 회귀의 훈련/검증 오차, k-겹 교차 검증, 하이퍼파라미터(차수) 선택, 시험 점수 한 번
import numpy as np

DEGREES = list(range(1, 10))


def make_data(n: int = 60, seed: int = 4):
    rng = np.random.default_rng(seed)
    x = rng.uniform(-1, 1, n)
    return x, np.sin(3 * x) + rng.normal(0, 0.3, n)


def split(x, y, n_dev: int = 30):
    return (x[:n_dev], y[:n_dev]), (x[n_dev:], y[n_dev:])  # development rows first, the test rows stay sealed


def fit(x, y, d: int):
    return np.linalg.lstsq(np.vander(x, d + 1), y, rcond=None)[0]


def mse(c, x, y) -> float:
    return float(np.mean((np.vander(x, len(c)) @ c - y) ** 2))


def folds(n: int, k: int):
    idx = np.arange(n)
    return [idx[i::k] for i in range(k)]


def cv_error(x, y, d: int, k: int = 5) -> float:
    errs = []
    for val in folds(len(x), k):
        tr = np.setdiff1d(np.arange(len(x)), val)
        errs.append(mse(fit(x[tr], y[tr], d), x[val], y[val]))
    return float(np.mean(errs))


def sweep(x, y):
    """Training error and cross-validated error for every degree."""
    return [mse(fit(x, y, d), x, y) for d in DEGREES], [cv_error(x, y, d) for d in DEGREES]


def pick(x, y) -> int:
    return DEGREES[int(np.argmin([cv_error(x, y, d) for d in DEGREES]))]


def peeking_gap(n_models: int = 300, n_rows: int = 20, seed: int = 0):
    """Random guessers on random labels. Best of many on the rows used to pick, then that winner on 500 fresh sets."""
    rng = np.random.default_rng(seed)
    labels, fresh = rng.integers(0, 2, n_rows), rng.integers(0, 2, (500, n_rows))
    guesses = rng.integers(0, 2, (n_models, n_rows))
    best = int(np.argmax((guesses == labels).mean(1)))
    return float((guesses[best] == labels).mean()), float((guesses[best] == fresh).mean())


if __name__ == "__main__":
    x, y = make_data()
    (xd, yd), (xt, yt) = split(x, y)
    tr, cv = sweep(xd, yd)
    d = pick(xd, yd)
    print("train", np.round(tr, 3).tolist())
    print("cv   ", np.round(cv, 3).tolist())
    print("picked degree", d, "cv", round(cv[d - 1], 3), "test", round(mse(fit(xd, yd, d), xt, yt), 3))
    print("mean-only test", round(float(np.var(yt)), 3), "degree 9 test", round(mse(fit(xd, yd, 9), xt, yt), 3))
    print("peeking best-of-300 on chosen rows vs fresh rows:", peeking_gap())
