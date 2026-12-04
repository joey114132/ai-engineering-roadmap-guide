# 레슨 12/02: 모델 허브(브랜치 대 커밋), 정적 배칭과 연속 배칭, 페이지로 나눈 KV 메모리를 순수 파이썬으로 만든다
import hashlib
import json

L = [8, 2, 2, 7, 2, 2]  # the lesson's six replies, in tokens
SLOTS = 3


class Hub:
    """A toy model hub: a branch name can move, a commit id never does."""

    def __init__(self):
        self.commits, self.branches = {}, {}

    def push(self, repo: str, files: dict, branch: str = "main") -> str:
        cid = hashlib.sha1(json.dumps(files, sort_keys=True).encode()).hexdigest()[:7]
        self.commits[(repo, cid)], self.branches[(repo, branch)] = files, cid
        return cid

    def pull(self, repo: str, ref: str = "main") -> tuple[str, dict]:
        cid = self.branches.get((repo, ref), ref)
        return cid, self.commits[(repo, cid)]  # KeyError for an unknown ref


def static(lengths: list[int], slots: int) -> dict:
    """Batches of `slots` replies leave together, so short ones wait for the longest. Returns {reply: (slot, start, end)}."""
    out, t = {}, 0
    for b in range(0, len(lengths), slots):
        batch = range(b, min(b + slots, len(lengths)))
        end = t + max(lengths[i] for i in batch)
        out.update({i: (s, t, end) for s, i in enumerate(batch)})
        t = end
    return out


def continuous(lengths: list[int], slots: int) -> dict:
    """A reply leaves the moment it finishes and the next waiting one takes its slot at once."""
    free, waiting, running, out, t = list(range(slots)), list(range(len(lengths))), {}, {}, 0
    while waiting or running:
        while waiting and free:
            running[waiting.pop(0)] = [free.pop(0), t, 0]
        t += 1
        for i in list(running):
            s, t0, done = running[i]
            if done + 1 == lengths[i]:
                out[i] = (s, t0, t)
                free = sorted(free + [s])
                del running[i]
            else:
                running[i][2] += 1
    return out


def total(sched: dict) -> int:
    return max(end for _, _, end in sched.values())


def busy(lengths: list[int], sched: dict, slots: int) -> float:
    """Share of slot-steps that did real work."""
    return sum(lengths) / (total(sched) * slots)


def kv_slots(lengths: list[int], block: int, reserve: int | None = None) -> int:
    """KV-cache token slots: reserve the longest reply for everyone, or hand out small blocks as a reply grows."""
    return reserve * len(lengths) if reserve else sum(-(-n // block) * block for n in lengths)


if __name__ == "__main__":
    s, c = static(L, SLOTS), continuous(L, SLOTS)
    print(f"static: {total(s)} steps, busy {busy(L, s, SLOTS):.0%}   continuous: {total(c)} steps, busy {busy(L, c, SLOTS):.0%}")
    print("KV slots: reserved", kv_slots(L, 2, reserve=8), "paged", kv_slots(L, 2))
