# 레슨 08/03: LoRA 로 작은 덧판만 훈련하고, 가중치를 적은 비트로 반올림해 줄이는 것을 numpy 로 만든다
import numpy as np


def lora_params(d: int, r: int) -> int:
    """Numbers LoRA trains for one d by d layer: two thin matrices, d by r and r by d."""
    return 2 * d * r


def make_task(d: int = 8, seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """A frozen layer W0 and the layer we want, W1 = W0 + a rank-2 change."""
    rng = np.random.default_rng(seed)
    W0 = rng.normal(0, 0.5, (d, d))
    return W0, W0 + rng.normal(0, 0.5, (d, 2)) @ rng.normal(0, 0.5, (2, d))


def lora_fit(W0, W1, r: int, steps: int = 400, lr: float = 0.05, seed: int = 0):
    """Train only A (r by d) and B (d by r) so (W0 + B A) x matches W1 x. W0 never changes."""
    rng = np.random.default_rng(seed)
    d = W0.shape[0]
    A, B = rng.normal(0, 0.1, (r, d)), np.zeros((d, r))  # B = 0: training starts from the frozen model
    X = rng.normal(size=(d, 64))
    losses = []
    for _ in range(steps):
        E = (W0 + B @ A) @ X - W1 @ X
        losses.append(float((E**2).mean()))
        G = 2 * E @ X.T / E.size  # gradient of the loss with respect to the overlay B A
        A, B = A - lr * B.T @ G, B - lr * G @ A.T
    return A, B, losses


def quantize(w, bits: int, block: int | None = None) -> np.ndarray:
    """Round to a symmetric grid. The step comes from the largest |w| in each block (the whole tensor if block is None)."""
    w = np.asarray(w, float)
    levels, size = 2 ** (bits - 1) - 1, block or w.size
    out = np.empty_like(w)
    for i in range(0, w.size, size):
        chunk = w[i:i + size]
        step = np.abs(chunk).max() / levels or 1.0
        out[i:i + size] = np.round(chunk / step) * step
    return out


def quant_error(w, bits: int, block: int | None = None) -> float:
    return float(np.abs(quantize(w, bits, block) - np.asarray(w)).mean())


def with_outlier(n: int = 1024, size: float = 30.0, seed: int = 0) -> np.ndarray:
    """Ordinary weights plus one huge one at index 0."""
    w = np.random.default_rng(seed).normal(0, 1, n)
    w[0] = size
    return w


def model_gb(n_params: float, bits: int) -> float:
    return n_params * bits / 8 / 1e9


if __name__ == "__main__":
    W0, W1 = make_task()
    for r in (1, 2):
        A, B, losses = lora_fit(W0, W1, r)
        print(f"rank {r}: loss {losses[0]:.3f} -> {losses[-1]:.5f}")
    print("LoRA trains", lora_params(4096, 8), "of", 4096 * 4096, "numbers in a 4096 layer")
    w = with_outlier()
    for bits in (8, 4):
        print(bits, "bits: per tensor", round(quant_error(w, bits), 4), "blocks of 64", round(quant_error(w, bits, 64), 4))
    print({b: model_gb(7e9, b) for b in (16, 8, 4)}, "GB for 7 billion weights")
