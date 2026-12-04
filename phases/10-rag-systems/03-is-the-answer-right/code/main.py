# 레슨 10/03: recall@k, MRR, 근거 충실도로 RAG 의 검색 단계와 답변 단계를 따로 채점한다
import math
import re

CORPUS = ["Returns are accepted within thirty days of delivery with a receipt.",
          "Refunds go back to the original payment card within five business days.",
          "Standard shipping takes about four days and costs a flat fee.",
          "Express shipping arrives the next day for an extra charge.",
          "Gift cards never expire and cannot be exchanged for cash.",
          "Opened software cannot be returned, only exchanged for the same title.",
          "Our store is closed on public holidays.",
          "Damaged items are replaced free of charge when reported within a week.",
          "Returns of gift cards are not accepted after delivery."]
QA = [("How long do I have to return an item", 0, "return window"),
      ("When will my refund arrive on my card", 1, "refund time"),
      ("Can I send back opened software", 5, "software"),
      ("What happens if my order shows up broken", 7, "broken item"),
      ("Do gift cards expire", 4, "gift cards")]
STOP = {"how", "long", "do", "i", "have", "to", "an", "a", "the", "of", "is", "are", "on", "my", "for", "can", "what", "when",
        "will", "if", "up", "and", "with", "within", "only", "be", "go", "our", "about", "or"}
CHATTY = " Shipping is always free."  # a sentence the generator invents


def words(text: str) -> set[str]:
    return {w.rstrip("s") for w in re.findall(r"[a-z]+", text.lower()) if w not in STOP}


def rank(query: str) -> list[int]:
    """Passages ordered by shared rare words (idf weighted), best first."""
    docs = [words(d) for d in CORPUS]
    idf = {w: math.log(len(docs) / sum(w in d for d in docs)) for d in docs for w in d}
    score = [sum(idf[w] for w in words(query) & d) for d in docs]
    return sorted(range(len(docs)), key=lambda i: -score[i])


def gold_rank(query: str, gold: int) -> int:
    return rank(query).index(gold) + 1


def recall_at_k(ranks: list[int], k: int) -> float:
    return sum(r <= k for r in ranks) / len(ranks)


def mrr(ranks: list[int]) -> float:
    return sum(1 / r for r in ranks) / len(ranks)


def supported(sentence: str, context: str, need: float = 0.6) -> bool:
    """A sentence is grounded when most of its content words appear in the retrieved context."""
    w = words(sentence)
    return len(w & words(context)) / len(w) >= need


def faithfulness(answer: str, context: str) -> float:
    parts = [s for s in re.split(r"(?<=[.!?])\s+", answer.strip()) if s]
    return sum(supported(s, context) for s in parts) / len(parts)


def evaluate(k: int = 3) -> dict:
    ranks = [gold_rank(q, g) for q, g, _ in QA]
    ctx = [" ".join(CORPUS[i] for i in rank(q)[:k]) for q, _, _ in QA]
    grounded = [CORPUS[rank(q)[0]] for q, _, _ in QA]  # a generator that copies the top passage
    return {"ranks": ranks, "recall@1": recall_at_k(ranks, 1), "recall@3": recall_at_k(ranks, 3), "mrr": mrr(ranks),
            "faith_grounded": sum(faithfulness(a, c) for a, c in zip(grounded, ctx)) / len(QA),
            "faith_chatty": sum(faithfulness(a + CHATTY, c) for a, c in zip(grounded, ctx)) / len(QA)}


if __name__ == "__main__":
    print({k: (round(v, 2) if isinstance(v, float) else v) for k, v in evaluate().items()})
