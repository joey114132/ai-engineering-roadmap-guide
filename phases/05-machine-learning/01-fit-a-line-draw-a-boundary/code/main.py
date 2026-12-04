# 레슨 05/01: numpy 로 만든 직선 회귀와 로지스틱 분류 경계, 경사 하강 기록과 기준선 비교
import numpy as np


def make_line_data(n: int = 30, seed: int = 0):  # scaled study time x in 0..1, a score y that rises with it
    rng = np.random.default_rng(seed)
    x = rng.uniform(0, 1, n)
    return x, 4 * x + 1 + rng.normal(0, 0.4, n)


def make_blobs(n: int = 40, seed: int = 1):
    rng = np.random.default_rng(seed)
    X = np.vstack([rng.normal([-1.0, -0.5], 0.8, (n, 2)), rng.normal([1.0, 0.8], 0.8, (n, 2))])
    return X, np.array([0] * n + [1] * n)


def mse(w: float, b: float, x, y) -> float:
    return float(np.mean((w * x + b - y) ** 2))


def baseline_mse(y) -> float:
    return float(np.var(y))  # always predict the mean


def fit_line_gd(x, y, lr: float = 0.5, steps: int = 300):  # returns (w, b, mse) per step
    w = b = 0.0
    hist = []
    for _ in range(steps):
        r = w * x + b - y
        w, b = w - lr * 2 * np.mean(r * x), b - lr * 2 * np.mean(r)
        hist.append((w, b, mse(w, b, x, y)))
    return hist


def fit_line_exact(x, y):
    A = np.column_stack([x, np.ones_like(x)])
    w, b = np.linalg.lstsq(A, y, rcond=None)[0]
    return float(w), float(b)


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


def predict_class(w, b, X, threshold: float = 0.5):
    return (sigmoid(X @ w + b) >= threshold).astype(int)


def accuracy(y, pred) -> float:
    return float(np.mean(y == pred))


def baseline_acc(y) -> float:
    return float(max(np.mean(y == 0), np.mean(y == 1)))  # always predict the common class


def recall(y, pred) -> float:
    return float(np.sum((pred == 1) & (y == 1)) / np.sum(y == 1))


def fit_logistic_gd(X, y, lr: float = 0.5, steps: int = 150):  # returns (w, b, log loss, accuracy) per step
    w, b = np.zeros(2), 0.0
    hist = []
    for _ in range(steps):
        p = sigmoid(X @ w + b)
        w, b = w - lr * X.T @ (p - y) / len(y), b - lr * np.mean(p - y)
        p = sigmoid(X @ w + b)
        loss = -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))
        hist.append((w.copy(), float(b), float(loss), accuracy(y, predict_class(w, b, X))))
    return hist


if __name__ == "__main__":
    x, y = make_line_data()
    w, b, loss = fit_line_gd(x, y)[-1]
    print(f"line: w={w:.2f} b={b:.2f} mse={loss:.3f} baseline={baseline_mse(y):.3f} exact={fit_line_exact(x, y)}")
    X, t = make_blobs()
    w2, b2, ll, acc = fit_logistic_gd(X, t)[-1]
    print(f"boundary: w={w2.round(2)} b={b2:.2f} loss={ll:.3f} accuracy={acc:.2f} baseline={baseline_acc(t):.2f}")
    print("recall at threshold 0.7/0.5/0.3:", [round(recall(t, predict_class(w2, b2, X, th)), 2) for th in (0.7, 0.5, 0.3)])
