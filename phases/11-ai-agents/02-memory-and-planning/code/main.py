# 레슨 11/02: 관련도와 최신도로 기억을 꺼내는 메모리와, 의존 순서와 재시도를 지키는 계획 실행기를 순수 파이썬으로 만든다
import json, pathlib, re  # noqa: E401
from graphlib import TopologicalSorter

FACTS = [("The user prefers Python over Java for scripts", 0), ("The user is allergic to peanuts", 1),
         ("The project deadline is on Friday", 2), ("The user likes short answers", 3)]
PLAN = {"load": [], "clean": ["load"], "stats": ["load"], "train": ["clean"], "report": ["train", "stats"]}  # step: steps it needs first
STOP = {"which", "what", "does", "do", "the", "is", "on", "for", "of", "over", "a", "to", "are"}  # question filler


def words(text: str) -> set[str]:
    return {w.rstrip("s") for w in re.findall(r"[a-z]+", text.lower()) if w not in STOP}


class Memory:
    def __init__(self, facts=()):
        self.items = [{"text": text, "t": t} for text, t in facts]

    def remember(self, text: str, t: float) -> None:
        self.items.append({"text": text, "t": t})

    def scores(self, query: str, now: float, half_life: float = 4.0) -> list[tuple[float, str]]:
        """Score = how much of the question the fact covers + a small bonus for being recent. No overlap, no score."""
        q, out = words(query), []
        for it in self.items:
            if rel := len(q & words(it["text"])) / len(q):
                out.append((rel + 0.3 * 0.5 ** ((now - it["t"]) / half_life), it["text"]))
        return out

    def recall(self, query: str, now: float, k: int = 2) -> list[str]:
        return [text for _, text in sorted(self.scores(query, now), reverse=True)[:k]]

    def save(self, path) -> None:
        pathlib.Path(path).write_text(json.dumps(self.items))

    @classmethod
    def load(cls, path) -> "Memory":
        return cls([(i["text"], i["t"]) for i in json.loads(pathlib.Path(path).read_text())])


def window(messages: list[str], budget: int) -> list[str]:  # short-term memory: newest messages that fit the word budget
    kept = []
    for msg in reversed(messages):
        if sum(len(m.split()) for m in kept) + len(msg.split()) > budget:
            break
        kept.insert(0, msg)
    return kept


def actions(fail_train: int) -> dict:  # fake steps: `train` raises on its first `fail_train` calls
    calls = []

    def train():
        calls.append(1)
        if len(calls) <= fail_train:
            raise RuntimeError("out of memory")
    return {s: train if s == "train" else (lambda: None) for s in PLAN}


def run_plan(plan: dict, acts: dict, retries: int = 1) -> list[tuple[str, int, str]]:
    # dependency order; a failing step is retried, and its dependents are skipped if it never succeeds
    ok, trace = set(), []
    for step in TopologicalSorter(plan).static_order():
        if not all(d in ok for d in plan[step]):
            trace.append((step, 0, "skipped"))
            continue
        for attempt in range(1, retries + 2):
            try:
                acts[step]()
            except RuntimeError:
                trace.append((step, attempt, "fail"))
            else:
                trace.append((step, attempt, "ok"))
                ok.add(step)
                break
    return trace


if __name__ == "__main__":
    print(Memory(FACTS).recall("which language does the user prefer for scripts", now=4), run_plan(PLAN, actions(fail_train=1)))
