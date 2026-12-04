# 레슨 16/02: 배치를 워커 k 개에 나눠 기울기를 평균 내는 데이터 병렬 학습과, 통신이 속도 향상을 깎는 시간 모델
import random

BATCH, T_EX, RING_MS = 256, 0.5, 20.0  # toy costs: 0.5 ms per example, and 20 ms for the ideal one-way pass of the gradients over the links


def make_data(seed: int = 0, n: int = BATCH) -> list[tuple[float, float]]:
    rng = random.Random(seed)
    xs = [rng.uniform(-1, 1) for _ in range(n)]
    return [(x, 2 * x + 1 + rng.gauss(0, 0.1)) for x in xs]  # the line y = 2x + 1 plus noise


def shard(rows, k: int) -> list[list]:
    """Deal the rows out to k workers, like cards."""
    return [rows[i::k] for i in range(k)]


def grad(w: float, b: float, rows) -> list[float]:
    """Mean-squared-error gradient [dw, db] of one worker's rows."""
    err = [(w * x + b - y, x) for x, y in rows]
    return [2 * sum(e * x for e, x in err) / len(rows), 2 * sum(e for e, _ in err) / len(rows)]


def allreduce(grads, sizes) -> list[float]:
    """Every worker ends up with the average gradient, weighted by how many rows each one held."""
    total = sum(sizes)
    return [sum(g[i] * n for g, n in zip(grads, sizes)) / total for i in range(2)]


def train(k: int, steps: int = 40, lr: float = 0.3, seed: int = 0) -> dict:
    rows = make_data(seed)
    parts = shard(rows, k)
    w = b = 0.0
    loss, path = [], []
    for _ in range(steps):
        path.append((w, b))
        loss.append(sum((w * x + b - y) ** 2 for x, y in rows) / len(rows))
        dw, db = allreduce([grad(w, b, p) for p in parts], [len(p) for p in parts])  # each worker's grad could run on its own GPU
        w, b = w - lr * dw, b - lr * db
    return {"w": w, "b": b, "loss": loss, "path": path}


def step_time(k: int) -> float:
    """ms per step: compute shrinks as 1/k, a ring all-reduce adds 2(k-1)/k times RING_MS."""
    return BATCH * T_EX / k + (0 if k == 1 else 2 * (k - 1) / k * RING_MS)


def speedup(k: int) -> float:
    return step_time(1) / step_time(k)


if __name__ == "__main__":
    print("loss after 40 steps, 1 worker vs 4:", train(1)["loss"][-1], train(4)["loss"][-1])
    for k in (1, 2, 4, 8, 16):
        print(f"{k:2d} workers: {step_time(k):6.1f} ms/step  speedup x{speedup(k):.2f}  efficiency {speedup(k) / k:.0%}")
