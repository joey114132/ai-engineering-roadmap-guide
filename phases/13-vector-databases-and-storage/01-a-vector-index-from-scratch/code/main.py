# 레슨 13/01: 전수 검색과 군집 색인(IVF)을 순수 파이썬으로 만들고 probe 수에 따른 재현율과 작업량을 잰다
import math
import random

N, LISTS, K = 600, 12, 5  # points, lists (clusters), neighbours wanted


def make_data(n: int, seed: int = 3) -> list[tuple[float, float]]:
    """Points in 2D around six centres, so the picture can be drawn."""
    rng = random.Random(seed)
    centres = [(2 * math.cos(i * math.pi / 3), 2 * math.sin(i * math.pi / 3)) for i in range(6)]
    return [(cx + rng.gauss(0, 0.9), cy + rng.gauss(0, 0.9)) for cx, cy in (centres[rng.randrange(6)] for _ in range(n))]


def make_queries(n: int = 60, seed: int = 9) -> list[tuple[float, float]]:
    rng = random.Random(seed)
    return [(rng.uniform(-4, 4), rng.uniform(-4, 4)) for _ in range(n)]


def d2(a, b) -> float:
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2  # squared distance: same order as distance, no sqrt needed


def brute(points, q, k: int) -> list[int]:
    """Exact answer: compare the query with every point."""
    return sorted(range(len(points)), key=lambda i: d2(points[i], q))[:k]


def build(points, lists: int, iters: int = 10, seed: int = 1):
    """k-means picks the list centres, then each point joins the list of its nearest centre."""
    centres = random.Random(seed).sample(points, lists)
    for _ in range(iters):
        groups = [[] for _ in centres]
        for p in points:
            groups[min(range(lists), key=lambda j: d2(p, centres[j]))].append(p)
        centres = [(sum(x for x, _ in g) / len(g), sum(y for _, y in g) / len(g)) if g else centres[j] for j, g in enumerate(groups)]
    out = [[] for _ in centres]
    for i, p in enumerate(points):
        out[min(range(lists), key=lambda j: d2(p, centres[j]))].append(i)
    return centres, out


def search(index, points, q, k: int, nprobe: int):
    """Look only inside the `nprobe` lists whose centres are nearest the query. Returns (ids, distance checks, probed lists)."""
    centres, lists = index
    probed = sorted(range(len(centres)), key=lambda j: d2(q, centres[j]))[:nprobe]
    cand = [i for j in probed for i in lists[j]]
    return sorted(cand, key=lambda i: d2(points[i], q))[:k], len(centres) + len(cand), probed


def recall(found: list[int], truth: list[int]) -> float:
    return len(set(found) & set(truth)) / len(truth)


def evaluate(index, points, queries, k: int, nprobe: int) -> tuple[float, float]:
    """Mean recall and mean distance checks over many queries."""
    runs = [(search(index, points, q, k, nprobe), brute(points, q, k)) for q in queries]
    return sum(recall(r[0], t) for r, t in runs) / len(runs), sum(r[1] for r, _ in runs) / len(runs)


if __name__ == "__main__":
    P, idx, qs = make_data(N), None, make_queries()
    idx = build(P, LISTS)
    print(f"brute force: recall 1.00, {N} distance checks")
    for n in (1, 2, 3):
        r, ops = evaluate(idx, P, qs, K, n)
        print(f"nprobe={n}: recall {r:.2f}, {ops:.0f} distance checks")
