# 레슨 13/02: 사전 필터와 사후 필터, 벡터 저장 용량, int8 양자화가 재현율에 주는 영향을 순수 파이썬으로 잰다
import random


def d2(a, b) -> float:
    return sum((x - y) ** 2 for x, y in zip(a, b))


def make_world(n: int = 600, seed: int = 5):
    """Points in 2D, each with a random tag in [0, 1). A filter 'tag < s' keeps a share s of them."""
    rng = random.Random(seed)
    points = [(rng.uniform(-4, 4), rng.uniform(-4, 4)) for _ in range(n)]
    tags = [rng.random() for _ in points]
    return points, tags, [(rng.uniform(-3, 3), rng.uniform(-3, 3)) for _ in range(60)]


def nearest(points, q, k: int, ids=None) -> list[int]:
    return sorted(range(len(points)) if ids is None else ids, key=lambda i: d2(points[i], q))[:k]


def post_filter(points, tags, q, k: int, s: float) -> list[int]:
    """Search first, filter after: some of the k nearest fail the filter and vanish."""
    return [i for i in nearest(points, q, k) if tags[i] < s]


def pre_filter(points, tags, q, k: int, s: float) -> list[int]:
    """Filter first, search among the survivors: the k results stay k."""
    return nearest(points, q, k, [i for i in range(len(points)) if tags[i] < s])


def mean_results(fn, points, tags, queries, k: int, s: float) -> float:
    return sum(len(fn(points, tags, q, k, s)) for q in queries) / len(queries)


def vector_bytes(n: int, dim: int, bytes_each: int) -> int:
    return n * dim * bytes_each


def make_vectors(n: int = 600, dim: int = 16, seed: int = 2):
    """Higher-dimensional vectors in four clumps, plus queries near stored vectors."""
    rng = random.Random(seed)
    vecs = [[rng.gauss(0, 1) + (3 if j == c % 4 else 0) for j in range(dim)] for c in range(n)]
    return vecs, [[x + rng.gauss(0, 0.3) for x in vecs[rng.randrange(n)]] for _ in range(40)]


def to_int8(vecs):
    """Scale so the biggest number maps to 127, then round every number to a whole step."""
    scale = max(abs(x) for v in vecs for x in v) / 127
    return [[round(x / scale) for x in v] for v in vecs], scale


def int8_recall(vecs, queries, k: int) -> float:
    codes, scale = to_int8(vecs)
    hit = 0.0
    for q in queries:
        truth = set(nearest(vecs, q, k))
        hit += len(truth & set(nearest(codes, [x / scale for x in q], k))) / k
    return hit / len(queries)


if __name__ == "__main__":
    P, T, QS = make_world()
    for s in (1.0, 0.5, 0.25, 0.1, 0.02):
        print(f"filter keeps {s:.0%}: post-filter {mean_results(post_filter, P, T, QS, 5, s):.2f} results, pre-filter {mean_results(pre_filter, P, T, QS, 5, s):.2f}")
    V, qs = make_vectors()
    print("1M x 768 numbers:", vector_bytes(10**6, 768, 4) / 1e9, "GB as float32,", vector_bytes(10**6, 768, 1) / 1e9, "GB as int8; int8 recall", round(int8_recall(V, qs, 5), 3))
