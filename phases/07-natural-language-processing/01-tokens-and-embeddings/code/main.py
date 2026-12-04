# 레슨 07/01: 처음부터 만드는 BPE 토크나이저와, 낱말이 함께 나오는 횟수에서 뽑은 2차원 임베딩
from collections import Counter

import numpy as np

WORDS = {"walking": 6, "talking": 5, "walked": 4, "talked": 4, "walks": 2, "talks": 3}  # word -> how often it appears
ANIMALS, FOODS = ["cat", "dog", "mouse", "bird"], ["apple", "bread", "rice", "soup"]
TEMPLATES = [(ANIMALS, ["the {a} chased the {b}", "the {a} slept on the mat", "a {a} ran home", "the {a} saw a {b}"]),
             (FOODS, ["i ate the {a} at noon", "the {a} tasted sweet", "she bought {a} today", "we cooked the {a} and {b}"])]


def pair_counts(words: dict) -> Counter:
    return Counter(p for w, f in words.items() for p in zip(w, w[1:]) for _ in range(f))  # each pair counted once per word use


def merge(w: tuple, pair: tuple) -> tuple:
    out, i = [], 0
    while i < len(w):
        j = 2 if w[i:i + 2] == pair else 1  # glue this pair into one token, or keep one token
        out.append("".join(w[i:i + j]))
        i += j
    return tuple(out)


def learn_bpe(words: dict, n: int) -> list:
    """Byte-pair encoding: n times, glue the most common neighbouring pair into one new token (first seen wins a tie)."""
    words, merges = {tuple(w): f for w, f in words.items()}, []
    for _ in range(n):
        counts = pair_counts(words)
        merges.append(max(counts, key=counts.get))
        words = {merge(w, merges[-1]): f for w, f in words.items()}
    return merges


def encode(word: str, merges: list) -> tuple:
    w = tuple(word)
    for pair in merges:
        w = merge(w, pair)
    return w


def corpus_tokens(words: dict, merges: list) -> int:
    return sum(len(encode(w, merges)) * f for w, f in words.items())


RNG = np.random.default_rng(0)
SENTENCES = [str(RNG.choice(ts)).format(**dict(zip("ab", RNG.choice(k, 2, replace=False)))) for k, ts in TEMPLATES for _ in range(60)]


def embed(sents: list, dim: int = 2, window: int = 2):
    """Count which words appear near each other, keep the surprising pairs (PPMI), then squeeze with SVD."""
    vocab = sorted({w for s in sents for w in s.split()})
    ix, M = {w: i for i, w in enumerate(vocab)}, np.zeros((len(vocab), len(vocab)))
    for t in (s.split() for s in sents):
        for i, w in enumerate(t):
            for j in range(max(0, i - window), min(len(t), i + window + 1)):
                M[ix[w], ix[t[j]]] += j != i
    p = M / M.sum()
    with np.errstate(divide="ignore", invalid="ignore"):
        ppmi = np.maximum(np.log(p / (p.sum(1, keepdims=True) * p.sum(0, keepdims=True))), 0)
    U, s, _ = np.linalg.svd(np.nan_to_num(ppmi, posinf=0, neginf=0))
    return vocab, U[:, :dim] * s[:dim]


def cosine(a: np.ndarray, b: np.ndarray) -> float:
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))


def nearest(word: str, vocab: list, E: np.ndarray, k: int = 3) -> list:
    i = vocab.index(word)
    return sorted((w for w in vocab if w != word), key=lambda w: -cosine(E[i], E[vocab.index(w)]))[:k]


if __name__ == "__main__":
    merges = learn_bpe(WORDS, 7)
    print("walking ->", encode("walking", merges), " unseen walker ->", encode("walker", merges))
    vocab, E = embed(SENTENCES)
    print("nearest to cat:", nearest("cat", vocab, E))
