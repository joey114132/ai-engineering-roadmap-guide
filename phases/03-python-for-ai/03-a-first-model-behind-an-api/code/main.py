# 레슨 03/03: 로지스틱 회귀를 직접 학습하고 JSON 으로 저장한 뒤 요청을 검증해서 200 또는 422 로 답하는 API 의 핵심 로직을 만든다
import json
import math

import numpy as np

# an email is [number of links, number of exclamation marks]; 1 means spam
X = np.array([[0, 0], [1, 0], [0, 1], [1, 1], [4, 3], [5, 2], [6, 4], [3, 5]], dtype=float)
Y = np.array([0, 0, 0, 0, 1, 1, 1, 1], dtype=float)
FIELDS = ("links", "exclaims")


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


def loss(w, b, X, Y) -> float:
    p = sigmoid(X @ w + b)
    return float(-np.mean(Y * np.log(p) + (1 - Y) * np.log(1 - p)))


def grad(w, b, X, Y):
    """Slope of the loss: the average of (predicted - true) times each input."""
    r = sigmoid(X @ w + b) - Y
    return X.T @ r / len(Y), float(r.mean())


def train(X, Y, lr: float = 0.5, steps: int = 500) -> dict:
    w, b = np.zeros(X.shape[1]), 0.0
    for _ in range(steps):
        gw, gb = grad(w, b, X, Y)
        w, b = w - lr * gw, b - lr * gb
    return {"w": w.tolist(), "b": b}


def save(model: dict) -> str:
    return json.dumps(model)


def load(text: str) -> dict:
    return json.loads(text)


def predict(model: dict, x) -> float:
    return float(sigmoid(np.dot(model["w"], x) + model["b"]))


def parse(body) -> list[float]:
    """Check a request body field by field and raise ValueError that names the first problem."""
    if not isinstance(body, dict):
        raise ValueError("body must be a JSON object")
    out = []
    for f in FIELDS:
        v = body.get(f)
        if v is None:
            raise ValueError(f"missing field: {f}")
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            raise ValueError(f"{f} must be a number")
        if not math.isfinite(v) or v < 0:
            raise ValueError(f"{f} must be zero or more")
        out.append(float(v))
    return out


def handle(model: dict, body) -> tuple[int, dict]:
    """The whole API in one function, with no web framework: (status code, JSON body)."""
    try:
        x = parse(body)
    except ValueError as e:
        return 422, {"error": str(e)}
    p = predict(model, x)
    return 200, {"spam_probability": round(p, 4), "label": "spam" if p >= 0.5 else "ok"}


if __name__ == "__main__":
    model = train(X, Y)
    print("loss", round(loss(np.zeros(2), 0.0, X, Y), 3), "->", round(loss(np.array(model["w"]), model["b"], X, Y), 3))
    for body in ({"links": 5, "exclaims": 1}, {"links": 0, "exclaims": 0}, {"links": 5}):
        print(body, handle(model, body))
