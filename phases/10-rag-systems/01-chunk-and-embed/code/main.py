# 레슨 10/01: 줄바꿈 정리, 고정 길이 청크와 문장 청크, 해시 기반 장난감 임베딩과 코사인 점수
import math
import re
import zlib

RAW = ("The Maple Street library opens at nine on week-\ndays. Members may borrow six books for three\nweeks. "
       "Late books cost ten cents a day. The reading room\nis quiet after noon. Children under twelve need a\n"
       "parent for the evening classes.")
QUERY = "how many books can a member borrow"
SIZE, OVERLAP = 75, 15
STOP = {"a", "the", "for", "how", "many", "can", "at", "on", "is", "after", "under", "need", "may"}


def clean(text: str) -> str:
    """Re-join words split at a line end, then turn line breaks into spaces."""
    return re.sub(r"\s*\n\s*", " ", re.sub(r"-\n(\w)", r"\1", text)).strip()


def sentence_spans(text: str) -> list[tuple[int, int]]:
    return [(m.start(), m.end() - len(m[0]) + len(m[0].rstrip())) for m in re.finditer(r"[^.!?]+[.!?]\s*", text)]


def fixed_chunks(text: str, size: int, overlap: int) -> list[tuple[int, int]]:
    """Cut every `size` characters, stepping back `overlap`. It ignores where sentences end."""
    out, i = [], 0
    while True:
        j = min(i + size, len(text))
        out.append((i, j))
        if j == len(text):
            return out
        i += size - overlap


def sentence_chunks(text: str, size: int) -> list[tuple[int, int]]:
    """Pack whole sentences until the next one would not fit."""
    out = []
    for s, e in sentence_spans(text):
        if out and e - out[-1][0] <= size:
            out[-1] = (out[-1][0], e)
        else:
            out.append((s, e))
    return out


def cut_count(text: str, chunks: list[tuple[int, int]]) -> int:
    """How many sentences no single chunk holds whole."""
    return sum(not any(a <= s and e <= b for a, b in chunks) for s, e in sentence_spans(text))


def embed(text: str, dim: int = 64) -> list[float]:
    """Toy embedding: each word adds 1 to one of `dim` slots chosen by a hash, then scale to length 1."""
    v = [0.0] * dim
    for w in re.findall(r"[a-z]+", text.lower()):
        if w not in STOP:
            v[zlib.crc32(w.rstrip("s").encode()) % dim] += 1
    n = math.sqrt(sum(x * x for x in v)) or 1.0
    return [x / n for x in v]


def cosine(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b))  # both are unit length, so the dot product is the cosine


def answer_span(text: str) -> tuple[int, int]:
    return next(s for s in sentence_spans(text) if "borrow" in text[s[0]:s[1]])


def top_chunk(text: str, query: str, chunks: list[tuple[int, int]]) -> tuple[tuple[int, int], float]:
    q = embed(query)
    return max(((c, cosine(q, embed(text[c[0]:c[1]]))) for c in chunks), key=lambda t: t[1])


if __name__ == "__main__":
    t = clean(RAW)
    for name, ch in (("fixed", fixed_chunks(t, SIZE, OVERLAP)), ("sentence", sentence_chunks(t, SIZE))):
        span, score = top_chunk(t, QUERY, ch)
        print(f"{name}: {len(ch)} chunks, {cut_count(t, ch)} sentences cut, best chunk score {score:.2f}: {t[span[0]:span[1]]!r}")
