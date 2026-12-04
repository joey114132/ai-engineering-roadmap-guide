# 레슨 01/03: 경우의 수를 세어 확률을 구하고 스팸 필터의 조건부 확률을 세기와 시뮬레이션으로 확인한다
import itertools
import math
import random


def comb(n: int, k: int) -> int:
    """Ways to choose k of n things when order does not matter."""
    if n < 0 or k < 0:
        raise ValueError("n and k must not be negative")
    if k > n:
        return 0
    return math.prod(range(n - k + 1, n + 1)) // math.prod(range(1, k + 1))


def count_outcomes(dice: int, event) -> tuple[int, int]:
    """List every roll of fair dice. Returns (all outcomes, outcomes where event(roll) is true)."""
    rolls = list(itertools.product(range(1, 7), repeat=dice))
    return len(rolls), sum(1 for r in rolls if event(r))


def check(*ps: float) -> None:
    if any(not 0 <= p <= 1 for p in ps):
        raise ValueError("a probability must be between 0 and 1")


def counts(n: int, prior: float, tpr: float, fpr: float) -> dict[str, int]:
    """Picture n emails: how many spam or good ones the filter flags or lets pass."""
    check(prior, tpr, fpr)
    spam = round(n * prior)
    sf, gf = round(spam * tpr), round((n - spam) * fpr)
    return {"spam_flagged": sf, "spam_missed": spam - sf, "good_flagged": gf, "good_passed": n - spam - gf}


def bayes(prior: float, tpr: float, fpr: float) -> float:
    """P(spam | flagged) = flagged spam / all flagged mail, written with probabilities."""
    check(prior, tpr, fpr)
    return prior * tpr / (prior * tpr + (1 - prior) * fpr)


def simulate(n: int, prior: float, tpr: float, fpr: float, seed: int = 0) -> list[float]:
    """Stream n random emails. After each one, the share of spam among the flagged mail so far."""
    rng = random.Random(seed)
    spam_f = all_f = 0
    trace = []
    for _ in range(n):
        is_spam = rng.random() < prior
        if rng.random() < (tpr if is_spam else fpr):
            all_f += 1
            spam_f += is_spam
        trace.append(spam_f / all_f if all_f else float("nan"))
    return trace


if __name__ == "__main__":
    print("two dice, sum 7:", count_outcomes(2, lambda r: sum(r) == 7), " choose 2 of 5:", comb(5, 2))
    print(counts(10_000, 0.02, 0.99, 0.05), "exact", round(bayes(0.02, 0.99, 0.05), 4))
    print("after 100000 emails:", round(simulate(100_000, 0.02, 0.99, 0.05)[-1], 4))
