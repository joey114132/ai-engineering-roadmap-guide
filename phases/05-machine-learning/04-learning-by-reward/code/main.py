# 레슨 05/04: numpy 로 만든 복도 환경과 표 형태 Q-learning, 에피소드별 Q 표와 걸음 수 기록
import numpy as np

GOAL, CAP = 5, 50  # states 0..5 in a row, the reward sits at state 5, an episode is cut at CAP steps


def step(s: int, a: int):
    """Action 0 steps left, 1 steps right. The left wall blocks. Reaching the goal pays 1 and ends the episode."""
    s2 = min(max(s + (1 if a else -1), 0), GOAL)
    return s2, float(s2 == GOAL), s2 == GOAL


def train(episodes: int = 200, alpha: float = 0.5, gamma: float = 0.9, eps: float = 0.2, seed: int = 0):
    """Q-learning. Returns one (Q table, steps used) pair per episode."""
    rng = np.random.default_rng(seed)
    Q, hist = np.zeros((GOAL + 1, 2)), []
    for _ in range(episodes):
        s, n, done = 0, 0, False
        while not done and n < CAP:
            a = rng.integers(2) if rng.random() < eps else rng.choice(np.flatnonzero(Q[s] == Q[s].max()))  # ties break at random
            s2, r, done = step(s, a)
            Q[s, a] += alpha * (r + gamma * Q[s2].max() * (not done) - Q[s, a])
            s, n = s2, n + 1
        hist.append((Q.copy(), n))
    return hist


def random_walk_steps(trials: int = 200, seed: int = 1) -> float:
    rng, total = np.random.default_rng(seed), 0
    for _ in range(trials):
        s, n, done = 0, 0, False
        while not done and n < CAP:
            s, _, done = step(s, rng.integers(2))
            n += 1
        total += n
    return total / trials


if __name__ == "__main__":
    hist = train()
    Q, steps = hist[-1][0], [h[1] for h in hist]
    print("policy", np.argmax(Q[:GOAL], axis=1).tolist(), "Q right", Q[:GOAL, 1].round(2).tolist())
    print("steps first 10", steps[:10], "mean last 20", np.mean(steps[-20:]), "random walk", random_walk_steps())
