# 레슨 02/01: dict 로 낱말을 세고 직접 만든 heap 과 dataclass 로 가장 자주 나온 낱말 k 개를 뽑는다
from dataclasses import dataclass

TEXT = "the model reads the text and the model writes the text then the user reads the answer and the model learns from the text"


def count_words(words: list[str]) -> dict[str, int]:
    """A dict finds a word in one lookup, however many words it holds."""
    counts: dict[str, int] = {}
    for w in words:
        counts[w.lower()] = counts.get(w.lower(), 0) + 1
    return counts


@dataclass(frozen=True)
class Entry:
    """One word with its count. 'Smaller' means a lower rank: fewer uses, or later in the alphabet on a tie."""
    count: int
    word: str

    def __lt__(self, other: "Entry") -> bool:
        return (self.count, other.word) < (other.count, self.word)


class Heap:
    """A min-heap in a list: the parent of slot i is slot (i - 1) // 2, and the smallest item sits in slot 0."""

    def __init__(self) -> None:
        self.a: list = []

    def __len__(self) -> int:
        return len(self.a)

    def peek(self):
        return self.a[0]

    def push(self, x) -> None:
        a = self.a
        a.append(x)
        i = len(a) - 1
        while i and a[i] < a[(i - 1) // 2]:  # swap up while smaller than the parent
            a[i], a[(i - 1) // 2] = a[(i - 1) // 2], a[i]
            i = (i - 1) // 2

    def pop(self):
        a = self.a
        if not a:
            raise IndexError("pop from an empty heap")
        a[0], a[-1] = a[-1], a[0]
        top, i = a.pop(), 0
        while a:  # swap down with the smaller child until it is no longer bigger than both
            j = min((c for c in (2 * i + 1, 2 * i + 2) if c < len(a)), key=lambda c: a[c], default=i)
            if not a[j] < a[i]:
                break
            a[i], a[j] = a[j], a[i]
            i = j
        return top


def top_k(words: list[str], k: int) -> list[tuple[str, int]]:
    """Keep only the k best in the heap. The weakest sits on top, so it is the one pushed out."""
    h = Heap()
    for w, c in count_words(words).items():
        h.push(Entry(c, w))
        if len(h) > k:
            h.pop()
    return [(e.word, e.count) for e in reversed([h.pop() for _ in range(len(h))])]


def scan_steps(pairs: list[tuple[str, int]], word: str) -> int:
    """Steps a list needs to find a word: one comparison per item until it is found."""
    return next((n for n, (w, _) in enumerate(pairs, 1) if w == word), len(pairs))


def stream_top(words: list[str], k: int) -> list[list[tuple[str, int]]]:
    return [top_k(words[: i + 1], k) for i in range(len(words))]


if __name__ == "__main__":
    print("top 3:", top_k(TEXT.split(), 3))
