# 레슨 18/02: 문서를 조각내 단어 가중치 벡터로 바꾸고 가까운 조각을 찾아 출처와 함께 답하는 작은 RAG 도우미
import math
import re
from collections import Counter

import numpy as np

DOCS = {
    "returns": "Returns are accepted within thirty days of delivery. The item must be unused and in its original box. To start a return, open the Orders page and press Return item. A prepaid label is emailed to you within one hour. Refunds go back to the original payment method within five business days after we receive the parcel. Gift purchases are refunded as store credit.",
    "shipping": "Orders ship within two business days. Standard delivery takes five business days. Express delivery takes two business days and costs a flat fee. We ship to every country in the European Union. Parcels over twenty kilograms are sent by freight and need a delivery appointment. Tracking links arrive by email when the parcel leaves our warehouse.",
    "warranty": "Every kettle has a two year warranty against defects. The warranty covers the heating base and the switch. It does not cover limescale, drops or use of the kettle on a gas stove. To claim, send the serial number found under the base and a photo of the problem. We repair or replace the kettle within ten business days.",
    "care": "Descale the kettle once a month with a cup of white vinegar and a cup of water. Bring it to a boil, let it stand for twenty minutes, then rinse twice. Never immerse the base in water. Wipe the outside with a damp cloth. The filter in the spout can be washed under a tap.",
}
QUESTIONS = [("How long do I have to return an item?", "thirty days"), ("How fast is express delivery?", "takes two business days and costs"),
             ("Does the warranty cover limescale?", "does not cover limescale"), ("How often should I descale it?", "once a month"),
             ("Where is the serial number?", "found under the base"), ("How do I get a prepaid label?", "emailed to you within one hour")]
OUTSIDE = "Who won the football match yesterday?"
STOP = set("a an the is are of to and in on for it with at by be we you your our do does how i".split())


def words(text: str) -> list[str]:
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP]


def chunk(text: str, size: int, overlap: int) -> list[str]:
    step = size - overlap
    return [text[i:i + size] for i in range(0, max(len(text) - overlap, 1), step)]


def build_index(size: int, overlap: int = 40) -> dict:
    items = [(src, i, c) for src, t in DOCS.items() for i, c in enumerate(chunk(t, size, overlap))]
    vocab = sorted({w for _, _, c in items for w in words(c)})
    df = Counter(w for _, _, c in items for w in set(words(c)))
    idf = np.array([math.log(len(items) / df[w]) + 1 for w in vocab])
    index = {w: j for j, w in enumerate(vocab)}
    return {"items": items, "index": index, "idf": idf, "mat": np.array([embed(c, index, idf) for _, _, c in items])}


def embed(text: str, index: dict, idf: np.ndarray) -> np.ndarray:
    v = np.zeros(len(index))
    for w, n in Counter(words(text)).items():
        if w in index:
            v[index[w]] = n
    v = v * idf
    return v / (np.linalg.norm(v) or 1.0)


def retrieve(ix: dict, question: str, k: int = 3) -> list[tuple[float, str, int, str]]:
    scores = ix["mat"] @ embed(question, ix["index"], ix["idf"])
    return [(float(scores[j]), *ix["items"][j]) for j in np.argsort(-scores)[:k]]


def answer(ix: dict, question: str, k: int = 3, min_score: float = 0.15) -> str:
    """Answer from the best chunk and cite it, or say not found when nothing is close enough."""
    score, src, i, text = retrieve(ix, question, k)[0]
    return "not found" if score < min_score else f"{text.strip()} [{src}#{i}]"


def recall_at(size: int, k: int) -> float:
    ix = build_index(size)
    return sum(any(phrase in c for _, _, _, c in retrieve(ix, q, k)) for q, phrase in QUESTIONS) / len(QUESTIONS)


if __name__ == "__main__":
    for size in (80, 200):
        print(size, "chunks", len(build_index(size)["items"]), "recall@1/@3", [round(recall_at(size, k), 2) for k in (1, 3)])
    ix = build_index(200)
    print([answer(ix, q)[-12:] for q, _ in QUESTIONS], "|", answer(ix, OUTSIDE))
