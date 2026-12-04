# 레슨 10/02: 정확 벡터 검색, BM25, 순위 합치기(RRF), 질문과 글을 함께 보는 재정렬기를 순수 파이썬으로 만든다
import math
import re

DOCS = ["Error E1234 means the pump lost pressure after the update.",
        "A pump loses pressure when its hose leaks, so check the hose first.",
        "Pressure cookers cook dried beans quickly.",
        "Error E9876 means the sensor is offline.",
        "Replace a leaking hose with a new hose clamp.",
        "The pasta needs ten minutes in boiling water.",
        "Pump manuals list every error code and its meaning."]
QUERY = "what does E1234 mean"
STOP = {"what", "for", "why", "does", "a", "the", "is", "its", "and", "so", "with", "when", "after", "in", "every", "for", "of"}
SAME = {"lost": "lose", "loses": "lose", "leaks": "leak", "leaking": "leak", "means": "mean", "meaning": "mean"}  # words that share a meaning


def words(text: str) -> list[str]:
    return [SAME.get(w, w) for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP]


def meaning(text: str) -> dict[str, float]:
    """Toy dense vector: counts of known meaning-words only, scaled to length 1. A code like e1234 is unknown to it."""
    v: dict[str, float] = {}
    for w in words(text):
        if not any(c.isdigit() for c in w):
            v[w] = v.get(w, 0) + 1
    n = math.sqrt(sum(x * x for x in v.values())) or 1.0
    return {w: x / n for w, x in v.items()}


def dense_rank(query: str, docs: list[str]) -> list[int]:
    """Exact search: score every stored vector and sort. Real vector databases skip most of this work."""
    q, index = meaning(query), [meaning(d) for d in docs]
    score = [sum(x * v.get(w, 0) for w, x in q.items()) for v in index]
    return sorted(range(len(docs)), key=lambda i: -score[i])


def bm25_rank(query: str, docs: list[str], k1: float = 1.5, b: float = 0.75) -> list[int]:
    toks = [words(d) for d in docs]
    avg = sum(map(len, toks)) / len(toks)
    def idf(w):
        n = sum(w in t for t in toks)
        return math.log(1 + (len(toks) - n + 0.5) / (n + 0.5))
    score = [sum(idf(w) * t.count(w) * (k1 + 1) / (t.count(w) + k1 * (1 - b + b * len(t) / avg)) for w in set(words(query))) for t in toks]
    return sorted(range(len(docs)), key=lambda i: -score[i])


def rrf(rankings: list[list[int]], k: int = 60) -> list[int]:
    """Reciprocal rank fusion: a document earns 1/(k + rank) from every list it appears in."""
    score: dict[int, float] = {}
    for r in rankings:
        for pos, i in enumerate(r, 1):
            score[i] = score.get(i, 0) + 1 / (k + pos)
    return sorted(score, key=lambda i: -score[i])


def coverage(query: str, doc: str) -> float:
    """Toy cross-encoder: reads the question and one passage together and asks how much of the question the passage answers."""
    q = set(words(query))
    return len(q & set(words(doc))) / len(q)


def rerank(query: str, docs: list[str], ids: list[int]) -> list[int]:
    return sorted(ids, key=lambda i: -coverage(query, docs[i]))  # sorted is stable, so ties keep the fused order


if __name__ == "__main__":
    d, s = dense_rank(QUERY, DOCS), bm25_rank(QUERY, DOCS)
    f = rrf([d, s])
    print("dense", d[:4], "bm25", s[:4], "fused", f[:4], "reranked", rerank(QUERY, DOCS, f[:4]))
