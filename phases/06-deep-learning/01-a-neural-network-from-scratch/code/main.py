# 레슨 06/01: numpy 로 만든 은닉층 4칸짜리 신경망이 역전파로 XOR 을 배운다
import numpy as np

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], float)
Y = np.array([[0], [1], [1], [0]], float)  # XOR: the answer is 1 when exactly one input is 1


def sigmoid(z: np.ndarray) -> np.ndarray:
    return 1 / (1 + np.exp(-z))


def init(hidden: int = 4, seed: int = 1) -> dict:
    rng = np.random.default_rng(seed)
    return {"W1": rng.normal(0, 1, (2, hidden)), "b1": np.zeros(hidden), "W2": rng.normal(0, 1, (hidden, 1)), "b2": np.zeros(1)}


def forward(p: dict, X: np.ndarray):
    """Hidden layer bends the inputs with tanh, the output layer turns the result into a probability."""
    h = np.tanh(X @ p["W1"] + p["b1"])
    return h, sigmoid(h @ p["W2"] + p["b2"])


def loss(p: dict, X: np.ndarray, Y: np.ndarray) -> float:
    """Cross-entropy: large when the network is confident and wrong."""
    out = forward(p, X)[1]
    return float(-np.mean(Y * np.log(out + 1e-12) + (1 - Y) * np.log(1 - out + 1e-12)))


def grads(p: dict, X: np.ndarray, Y: np.ndarray) -> dict:
    """Backpropagation: pass the blame from the output back through each layer with the chain rule."""
    h, out = forward(p, X)
    d2 = (out - Y) / len(X)         # blame at the output (sigmoid plus cross-entropy collapses to this)
    d1 = (d2 @ p["W2"].T) * (1 - h ** 2)  # blame at the hidden layer: tanh slope is 1 - h^2
    return {"W2": h.T @ d2, "b2": d2.sum(0), "W1": X.T @ d1, "b1": d1.sum(0)}


def step(p: dict, X: np.ndarray, Y: np.ndarray, lr: float) -> dict:
    g = grads(p, X, Y)
    return {k: p[k] - lr * g[k] for k in p}


def train(p: dict, X: np.ndarray, Y: np.ndarray, lr: float = 0.5, steps: int = 3000):
    history = [loss(p, X, Y)]
    for _ in range(steps):
        p = step(p, X, Y, lr)
        history.append(loss(p, X, Y))
    return p, history


def accuracy(p: dict, X: np.ndarray, Y: np.ndarray) -> int:
    return int(((forward(p, X)[1] > 0.5) == (Y > 0.5)).sum())


if __name__ == "__main__":
    p, history = train(init(), X, Y)
    print(f"loss {history[0]:.3f} -> {history[-1]:.4f}, correct {accuracy(p, X, Y)}/4")
    print("outputs", np.round(forward(p, X)[1].ravel(), 3))
