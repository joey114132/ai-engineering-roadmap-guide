# 레슨 09/01: 탐욕, 온도, top-k, top-p 로 다음 낱말을 고르는 방법을 표준 라이브러리로 만든다
import math
import random

WORDS = ["sunny", "cloudy", "rainy", "warm", "cold", "windy", "purple", "banana"]
LOGITS = [3.0, 2.5, 2.0, 1.5, 1.2, 0.5, -1.0, -2.0]  # made-up scores for the word after "The weather today is"
TRANS = {  # made-up next-word odds for a tiny text generator
    "the": {"cat": .45, "dog": .35, "sun": .20}, "cat": {"the": .5, "sat": .3, "ran": .2},
    "dog": {"the": .5, "sat": .3, "ran": .2}, "sun": {"the": .6, "set": .4}, "sat": {"the": .6, "down": .4},
    "ran": {"the": .7, "away": .3}, "set": {"the": 1.0}, "down": {"the": 1.0}, "away": {"the": 1.0},
}


def softmax(z: list[float], T: float = 1.0) -> list[float]:
    top = max(z)
    e = [math.exp((x - top) / T) for x in z]
    return [x / sum(e) for x in e]


def renorm(p: list[float]) -> list[float]:
    return [x / sum(p) for x in p]


def top_k(p: list[float], k: int) -> list[float]:
    """Keep the k likeliest words, zero the rest, make the kept ones add up to one again."""
    keep = sorted(range(len(p)), key=lambda i: -p[i])[:k]
    return renorm([x if i in keep else 0.0 for i, x in enumerate(p)])


def top_p(p: list[float], q: float) -> list[float]:
    """Keep the fewest likeliest words whose probabilities add up to at least q."""
    keep, total = set(), 0.0
    for i in sorted(range(len(p)), key=lambda i: -p[i]):
        keep.add(i)
        total += p[i]
        if total >= q:
            break
    return renorm([x if i in keep else 0.0 for i, x in enumerate(p)])


def n_kept(p: list[float]) -> int:
    return sum(x > 0 for x in p)


def generate(n: int, T: float = 1.0, k: int | None = None, p: float | None = None,
             greedy: bool = False, seed: int = 0, start: str = "the") -> list[str]:
    """Write n words: temperature, then the optional top-k and top-p filters, then take the best or draw."""
    rng, out = random.Random(seed), [start]
    for _ in range(n):
        words = list(TRANS[out[-1]])
        pr = softmax([math.log(v) for v in TRANS[out[-1]].values()], T)
        pr = top_k(pr, k) if k else pr
        pr = top_p(pr, p) if p else pr
        out.append(words[pr.index(max(pr))] if greedy else rng.choices(words, pr)[0])
    return out


def repeat_rate(words: list[str]) -> float:
    """Share of word pairs that already appeared earlier in the text."""
    pairs = list(zip(words, words[1:]))
    return 1 - len(set(pairs)) / len(pairs)


if __name__ == "__main__":
    P = softmax(LOGITS)
    print([f"{w} {x:.3f}" for w, x in zip(WORDS, P)])
    print("top-k 3 keeps", n_kept(top_k(P, 3)), " top-p 0.9 keeps", n_kept(top_p(P, 0.9)))
    g = generate(14, greedy=True)
    print(" ".join(g), round(repeat_rate(g), 2))
    s = generate(14, p=0.9, seed=1)
    print(" ".join(s), round(repeat_rate(s), 2))
