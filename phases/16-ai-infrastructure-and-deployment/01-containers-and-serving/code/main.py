# 레슨 16/01: 요청 도착을 시간 순으로 흘려 보내며 batching 과 복제본 수가 지연과 처리량에 주는 영향을 재는 서빙 시뮬레이터
import math
import random

SETUP, PER_ITEM = 20.0, 5.0  # toy costs in ms: every model call pays SETUP once, plus PER_ITEM for each request in it


def cost(n: int) -> float:
    return SETUP + PER_ITEM * n


def arrivals(rate_per_s: float = 60, n: int = 600, seed: int = 0) -> list[float]:
    """Request arrival times in ms: random gaps that average 1000 / rate_per_s."""
    rng, t, out = random.Random(seed), 0.0, []
    for _ in range(n):
        t += rng.expovariate(rate_per_s / 1000)
        out.append(t)
    return out


def simulate(a, max_batch: int, max_wait: float, replicas: int = 1, ready_at=None):
    """Latency of each request, in arrival order, and the size of every batch.
    The server takes the oldest waiting request, then waits up to max_wait ms for a full batch."""
    free = list(ready_at) if ready_at else [0.0] * replicas  # when each replica can take work
    lat, sizes, i = [0.0] * len(a), [], 0
    while i < len(a):
        r = min(range(len(free)), key=free.__getitem__)
        t0 = max(free[r], a[i])  # this replica is free and a request is waiting
        full = a[i + max_batch - 1] if i + max_batch <= len(a) else math.inf  # when the batch would fill
        close = max(t0, min(full, a[i] + max_wait))
        j = i
        while j < len(a) and j - i < max_batch and a[j] <= close:
            j += 1
        done = close + cost(j - i)
        for k in range(i, j):
            lat[k] = done - a[k]
        free[r] = done
        sizes.append(j - i)
        i = j
    return lat, sizes


def pct(xs, q: float) -> float:
    s = sorted(xs)
    return s[min(len(s) - 1, int(q / 100 * len(s)))]


if __name__ == "__main__":
    a = arrivals()
    for name, kw in (("one by one", dict(max_batch=1, max_wait=0)), ("batch of 8", dict(max_batch=8, max_wait=10)),
                     ("two replicas", dict(max_batch=1, max_wait=0, replicas=2))):
        lat, sizes = simulate(a, **kw)
        print(f"{name:<13} p50={pct(lat, 50):7.0f} ms  p95={pct(lat, 95):7.0f} ms  mean batch={sum(sizes) / len(sizes):.1f}")
