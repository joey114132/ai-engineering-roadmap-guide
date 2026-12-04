# 레슨 17/02: 정규식 redaction 의 적중과 오탐과 누락을 세고, pickle 이 불러올 때 코드를 실행하는 것과 전역을 거절하는 로더를 만든다
import io
import pickle
import re

PATTERNS = {"EMAIL": r"[\w.+-]+@[\w-]+\.[\w.-]+", "PHONE": r"\+?\d[\d\s().-]{7,}\d"}
LOGS = [  # (log line, the personal data really in it)
    ("Mail jane.doe@example.com or call +82 10-1234-5678.", ["jane.doe@example.com", "+82 10-1234-5678"]),
    ("Order 12 shipped on 2026-01-02", []),
    ("Contact Jane Kim, 12 Oak Street", ["Jane Kim", "12 Oak Street"]),
    ("Reach bob@mail.org", ["bob@mail.org"]),
    ("Ticket 2026-03-04 closed", []),
    ("Phone 010-9999-1234", ["010-9999-1234"]),
]


def find(text: str) -> list[str]:
    """Every substring the patterns would hide."""
    return [m.group() for pat in PATTERNS.values() for m in re.finditer(pat, text)]


def redact(text: str) -> str:
    for label, pat in PATTERNS.items():
        text = re.sub(pat, f"[{label}]", text)
    return text


def score() -> dict[str, int]:
    """caught = real personal data hidden, missed = left visible, false_hits = harmless text hidden."""
    caught = missed = false_hits = 0
    for text, truth in LOGS:
        hit = find(text)
        caught += sum(t in hit for t in truth)
        missed += sum(t not in hit for t in truth)
        false_hits += sum(h not in truth for h in hit)
    return {"caught": caught, "missed": missed, "false_hits": false_hits}


class Evil:
    def __reduce__(self):  # pickle calls this callable when the blob is loaded
        return (print, ("code ran while loading the file",))


def evil_blob() -> bytes:
    return pickle.dumps(Evil())


class _NoGlobals(pickle.Unpickler):
    def find_class(self, module, name):  # plain numbers and lists need no global, so refuse every one
        raise pickle.UnpicklingError(f"global refused: {module}.{name}")


def safe_loads(blob: bytes):
    return _NoGlobals(io.BytesIO(blob)).load()


if __name__ == "__main__":
    print(score())
    try:
        safe_loads(evil_blob())
    except pickle.UnpicklingError as e:
        print("safe_loads:", e)
    pickle.loads(evil_blob())
