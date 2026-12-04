# 레슨 18/04: 취향 묶음이 있는 가짜 좋아요 행렬로 인기 순위, 아이템 유사도, SVD 추천을 같은 held-out 항목으로 비교하는 추천기
import numpy as np

N_USERS, N_ITEMS, GROUPS, K = 300, 60, 4, 10


def make_likes(seed: int = 0) -> np.ndarray:
    """Users x items matrix of 0/1 likes. Each user has one taste group of 15 items, and a few items are liked by everyone."""
    rng = np.random.default_rng(seed)
    group = rng.integers(0, GROUPS, N_USERS)
    item_group = np.arange(N_ITEMS) % GROUPS
    hit = np.zeros(N_ITEMS)
    hit[:6] = 0.3  # six items almost everyone has heard of
    p = np.where(group[:, None] == item_group[None, :], 0.22, 0.02) + hit[None, :]
    return (rng.random((N_USERS, N_ITEMS)) < p).astype(float)


def split(likes: np.ndarray, seed: int = 1) -> tuple[np.ndarray, np.ndarray]:
    """Hold out one liked item per user that has at least 3 likes. Returns train and held (-1 means no hold-out)."""
    rng = np.random.default_rng(seed)
    train, held = likes.copy(), np.full(len(likes), -1)
    for u in np.flatnonzero(likes.sum(axis=1) >= 3):
        held[u] = rng.choice(np.flatnonzero(likes[u]))
        train[u, held[u]] = 0
    return train, held


def popularity(train: np.ndarray) -> np.ndarray:
    return np.tile(train.sum(axis=0), (len(train), 1))


def item_item(train: np.ndarray) -> np.ndarray:
    norm = np.linalg.norm(train, axis=0) + 1e-9
    sim = (train.T @ train) / np.outer(norm, norm)  # item-item cosine similarity
    np.fill_diagonal(sim, 0)
    return train @ sim


def svd(train: np.ndarray, rank: int = 4) -> np.ndarray:
    u, s, vt = np.linalg.svd(train, full_matrices=False)
    return (u[:, :rank] * s[:rank]) @ vt[:rank]


def top_k(scores: np.ndarray, train: np.ndarray, k: int = K) -> np.ndarray:
    """Top items per user, never an item the user already liked. Users with no signal fall back to popularity."""
    s = scores.copy()
    cold = np.abs(s).sum(axis=1) == 0
    s[cold] = popularity(train)[cold]
    s[train > 0] = -np.inf
    return np.argsort(-s, axis=1)[:, :k]


def hit_rate(scores: np.ndarray, train: np.ndarray, held: np.ndarray, k: int = K) -> float:
    users = np.flatnonzero(held >= 0)
    top = top_k(scores, train, k)
    return float(np.mean([held[u] in top[u] for u in users]))


def compare(seed: int = 0) -> dict[str, float]:
    train, held = split(make_likes(seed))
    return {"popularity": hit_rate(popularity(train), train, held), "item_item": hit_rate(item_item(train), train, held),
            "svd": hit_rate(svd(train), train, held)}


if __name__ == "__main__":
    print({k: round(v, 2) for k, v in compare().items()})
