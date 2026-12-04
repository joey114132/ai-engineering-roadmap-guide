# 레슨 02/03: git 처럼 내용의 지문(해시)으로 커밋 사슬을 만들고 옛 커밋을 고치면 뒤의 id 가 모두 바뀌는 것을 확인한다
import hashlib
from collections import Counter


def blob_id(data: bytes) -> str:
    """The id git gives a file: SHA-1 of 'blob <size>', a zero byte, then the bytes."""
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def bits_differ(a: str, b: str) -> int:
    return bin(int(a, 16) ^ int(b, 16)).count("1")


class Repo:
    """A tiny repository. Shortcut: git's real tree and commit formats are binary, ours is text, so only blob ids match git."""

    def __init__(self) -> None:
        self.objects: dict[str, dict] = {}
        self.head: str | None = None

    def commit(self, files: dict[str, str], msg: str) -> str:
        blobs = {}
        for name, text in sorted(files.items()):
            blobs[name] = blob_id(text.encode())
            self.objects[blobs[name]] = {"content": text}
        body = "".join(f"{b} {n}\n" for n, b in blobs.items()) + f"parent {self.head}\n\n{msg}"  # the parent id is part of the text
        cid = hashlib.sha1(b"commit " + body.encode()).hexdigest()
        self.objects[cid] = {"parent": self.head, "files": blobs, "msg": msg}
        self.head = cid
        return cid

    def log(self) -> list[str]:
        out, cur = [], self.head
        while cur:
            out.append(cur)
            cur = self.objects[cur]["parent"]
        return out

    def checkout(self, cid: str) -> dict[str, str]:
        return {n: self.objects[b]["content"] for n, b in self.objects[cid]["files"].items()}

    def diff(self, a: str, b: str) -> list[str]:
        fa, fb = self.objects[a]["files"], self.objects[b]["files"]
        return sorted(n for n in set(fa) | set(fb) if fa.get(n) != fb.get(n))


def replay(history: list[tuple[dict[str, str], str]]) -> list[str]:
    """Commit a whole history into a fresh repository and return the ids, oldest first."""
    repo = Repo()
    return [repo.commit(files, msg) for files, msg in history]


def grep(lines: list[str], word: str) -> list[str]:
    return [ln for ln in lines if word in ln]


def uniq_count(lines: list[str]) -> list[tuple[int, str]]:
    """What `sort | uniq -c` prints: each different line once, with how many times it appeared."""
    return [(n, w) for w, n in sorted(Counter(lines).items())]


if __name__ == "__main__":
    print("hello blob:", blob_id(b"hello\n"))
    h = [({"a.txt": "v1\n"}, "init"), ({"a.txt": "v1\n", "b.txt": "data\n"}, "add data"), ({"a.txt": "v2\n", "b.txt": "data\n"}, "tune")]
    print([i[:7] for i in replay(h)], "->", [i[:7] for i in replay([({"a.txt": "V1\n"}, "init")] + h[1:])])
