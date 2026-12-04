# 레슨 08/01: 토큰 쪼개기, 다음 토큰 뽑기 반복, GPT-2 small 의 파라미터 수를 표준 라이브러리로 센다
import math
import random

TEXT = "the cat sat on the mat . the cat saw the dog . the dog sat on the log ."
WORDS = TEXT.split()
VOCAB = sorted(set(WORDS))
CHARS = sorted(set(TEXT.replace(" ", "▁")))
WORD_PIECES = CHARS + VOCAB + ["▁" + w for w in VOCAB]  # letters plus whole words


def tokenize(text: str, pieces: list[str]) -> list[str]:
    """Greedy longest match; a space becomes the marker ▁. A letter outside the pieces raises ValueError."""
    s, out = text.replace(" ", "▁"), []
    while s:
        p = max((q for q in pieces if s.startswith(q)), key=len)
        out.append(p)
        s = s[len(p):]
    return out


def next_logits(prev: str) -> list[float]:
    """One raw score per word: log of how often it followed prev in TEXT. Never seen after prev: -inf."""
    seen = [sum(1 for a, b in zip(WORDS, WORDS[1:]) if a == prev and b == w) for w in VOCAB]
    return [math.log(c) if c else float("-inf") for c in seen]


def softmax(logits: list[float], T: float = 1.0) -> list[float]:
    """Raw scores to probabilities that add up to one. Low T sharpens, high T flattens."""
    top = max(logits)
    e = [math.exp((z - top) / T) for z in logits]
    return [x / sum(e) for x in e]


def generate(start: str, n: int, T: float = 1.0, seed: int = 0) -> tuple[list[str], list[list[float]]]:
    """Write n more words: score, make probabilities, draw one, append, repeat. Also returns each step's probabilities."""
    rng, words, steps = random.Random(seed), [start], []
    for _ in range(n):
        p = softmax(next_logits(words[-1]), T)
        words.append(rng.choices(VOCAB, p)[0])
        steps.append(p)
    return words, steps


def gpt_parts(V: int = 50257, T: int = 1024, d: int = 768, L: int = 12) -> dict[str, int]:
    """Parameters of a GPT-2 style decoder by part: vocabulary V, context T, width d, L blocks. Weights and biases."""
    return {
        "token table": V * d,
        "position table": T * d,
        "attention": L * (d * 3 * d + 3 * d + d * d + d),
        "MLP": L * (d * 4 * d + 4 * d + 4 * d * d + d),
        "layer norms": (2 * L + 1) * 2 * d,
    }


def gpt_params(*cfg: int, **kw: int) -> int:
    return sum(gpt_parts(*cfg, **kw).values())


if __name__ == "__main__":
    for pieces in (CHARS, WORD_PIECES):
        print(len(tokenize("the cat sat", pieces)), "tokens:", tokenize("the cat sat", pieces))
    print({w: round(p, 2) for w, p in zip(VOCAB, softmax(next_logits("the"))) if p})
    print(" ".join(generate("the", 9, T=1.0, seed=4)[0]))
    print(gpt_params(), "parameters", {k: round(v / 1e6, 1) for k, v in gpt_parts().items()})
