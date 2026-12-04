# 레슨 07/02: scaled dot-product attention 을 처음부터 만들고 뜻에 따라 고리 위에 놓인 낱말을 질의로 고르는 예, 작은 트랜스포머 블록
import numpy as np

WORDS = ["cat", "dog", "bird", "mat", "sofa", "bed"]
ANGLES = [0, 35, 70, 180, 215, 250]  # degrees on a ring: animals on one side, furniture on the other
K = np.array([[np.cos(np.radians(a)), np.sin(np.radians(a))] for a in ANGLES])  # key vector per word, also used as its value


def query(deg: float) -> np.ndarray:
    return np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))])


def softmax(x: np.ndarray) -> np.ndarray:
    e = np.exp(x - x.max(-1, keepdims=True))
    return e / e.sum(-1, keepdims=True)


def attention(Q, K, V, scale=None, mask=None):
    """Score every key against each query, turn scores into weights that sum to 1, and mix the values with them."""
    s = (1 / np.sqrt(Q.shape[-1]) if scale is None else scale) * Q @ K.T
    if mask is not None:
        s = np.where(mask, s, -1e9)  # a blocked position gets a huge negative score, so its weight is zero
    w = softmax(s)
    return w @ V, w


def causal_mask(n: int) -> np.ndarray:
    return np.tril(np.ones((n, n), bool))  # token i may look at tokens 0..i only


def positions(n: int, d: int) -> np.ndarray:
    """Sine and cosine codes added to the tokens so that order is visible to attention."""
    pos, i = np.arange(n)[:, None], np.arange(d // 2)[None]
    ang = pos / 10000 ** (2 * i / d)
    return np.concatenate([np.sin(ang), np.cos(ang)], axis=1)


def init_block(d: int, seed: int = 0) -> dict:
    rng = np.random.default_rng(seed)
    return {k: rng.normal(0, d ** -0.5, (d, d)) for k in ("Wq", "Wk", "Wv", "Wo", "W1", "W2")}


def block(x: np.ndarray, P: dict) -> np.ndarray:
    """One transformer block: masked self-attention and a feed-forward layer, each added back to its input."""
    a, _ = attention(x @ P["Wq"], x @ P["Wk"], x @ P["Wv"], mask=causal_mask(len(x)))
    x = x + a @ P["Wo"]
    return x + np.maximum(x @ P["W1"], 0) @ P["W2"]


if __name__ == "__main__":
    for deg in (0, 100, 215):
        _, w = attention(query(deg)[None], K, K, scale=3.0)
        print(f"query at {deg:3d} degrees:", {n: round(float(v), 2) for n, v in zip(WORDS, w[0])})
