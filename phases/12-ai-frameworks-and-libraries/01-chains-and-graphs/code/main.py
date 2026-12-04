# 레슨 12/01: 체인(고정된 한 줄), 그래프(분기와 되돌아가기), 문장 검색을 순수 파이썬으로 만든다
import re

SENTS = ["A vector index stores one vector per chunk", "The query is embedded the same way", "The nearest chunks come back first"]
KEYS = ["stores", "embedded", "nearest"]  # a good answer must mention all three


class Step:
    """One link of a chain. `a | b` runs a first and feeds its result to b."""

    def __init__(self, fn):
        self.fn = fn

    def __call__(self, x):
        return self.fn(x)

    def __or__(self, other):
        return Step(lambda x: other(self(x)))


def words(text: str) -> set[str]:
    return set(re.findall(r"[a-z]+", text.lower()))


def retrieve(sents: list[str], question: str) -> str:
    """The sentence that shares the most words with the question (the first one on a tie)."""
    return max(sents, key=lambda s: len(words(s) & words(question)))


def covered(answer: list[str]) -> int:
    return sum(k in " ".join(answer) for k in KEYS)


def make_nodes(sents: list[str]) -> dict:
    """Each node takes the state dict and returns a new one."""
    def draft(s):
        return {**s, "answer": [retrieve(sents, s["question"])]}

    def check(s):
        return {**s, "missing": [k for k in KEYS if k not in " ".join(s["answer"])]}

    def revise(s):  # ask the index again, using the first missing key as the question
        return {**s, "answer": s["answer"] + [retrieve(sents, s["missing"][0])]}

    return {"draft": draft, "check": check, "revise": revise}


EDGES = {"draft": "check", "check": lambda s: "revise" if s["missing"] else "END", "revise": "check"}


def run_graph(nodes, edges, state, start, max_steps=20):
    """Run nodes until one points at END. An edge is a node name or a function of the state."""
    node, trace = start, []
    while node != "END":
        if len(trace) >= max_steps:
            raise RuntimeError(f"graph still running after max_steps={max_steps}")
        state = nodes[node](state)
        trace.append((node, state))
        node = edges[node](state) if callable(edges[node]) else edges[node]
    return state, trace


if __name__ == "__main__":
    q = "how does a vector index find chunks for a query"
    nodes = make_nodes(SENTS)
    once = (Step(nodes["draft"]) | Step(nodes["check"]))({"question": q})
    print("chain: 2 steps, missing", once["missing"])
    final, trace = run_graph(nodes, EDGES, {"question": q}, "draft")
    print(f"graph: {len(trace)} steps", [n for n, _ in trace], "missing", final["missing"])
