# 레슨 15/01: 실행마다 JSON 한 줄을 남기는 tracker, 내용 해시로 버전을 매기는 registry, 재현되는 장난감 학습
import hashlib
import json
import random
from pathlib import Path

LRS = [0.02, 0.05, 0.1, 0.3, 0.5, 1.2]  # learning rates tried in the lesson's sweep


def digest(blob: bytes) -> str:
    """A short fingerprint of the bytes: the same bytes always give the same 12 characters."""
    return hashlib.sha256(blob).hexdigest()[:12]


def make_data(seed: int = 0, n: int = 40) -> tuple[list[float], list[float]]:
    rng = random.Random(seed)
    xs = [rng.uniform(-1, 1) for _ in range(n)]
    return xs, [3 * x + 1 + rng.gauss(0, 0.1) for x in xs]  # the line y = 3x + 1 plus noise


def train(lr: float, steps: int = 30, seed: int = 0) -> list[float]:
    """Fit y = w*x + b by gradient descent. Returns the loss before each step and after the last."""
    xs, ys = make_data(seed)
    w = b = 0.0
    hist = []
    for _ in range(steps + 1):
        err = [w * x + b - y for x, y in zip(xs, ys)]
        hist.append(sum(e * e for e in err) / len(xs))
        w -= lr * 2 * sum(e * x for e, x in zip(err, xs)) / len(xs)
        b -= lr * 2 * sum(err) / len(xs)
    return hist


def log_run(path, params: dict, metrics: dict, data: str) -> None:
    """Append one JSON line: what you set, what you got, and which data you used."""
    with Path(path).open("a") as f:
        f.write(json.dumps({"params": params, "metrics": metrics, "data": data}) + "\n")


def read_runs(path) -> list[dict]:
    return [json.loads(line) for line in Path(path).read_text().splitlines()]


def best_run(path, metric: str = "loss") -> dict:
    return min(read_runs(path), key=lambda r: r["metrics"][metric])


def sweep(path, lrs, steps: int = 30, seed: int = 0) -> None:
    """Train once per learning rate and log every run, the failing ones too."""
    data = digest(repr(make_data(seed)).encode())
    for lr in lrs:
        log_run(path, {"lr": lr, "steps": steps, "seed": seed}, {"loss": train(lr, steps, seed)[-1]}, data)


class Registry:
    """Names map to numbered versions. A version is the fingerprint of the exact bytes."""

    def __init__(self):
        self.models: dict[str, list[str]] = {}

    def add(self, name: str, blob: bytes) -> int:
        versions = self.models.setdefault(name, [])
        h = digest(blob)
        if h not in versions:  # identical bytes are not a new version
            versions.append(h)
        return versions.index(h) + 1

    def get(self, name: str, version: int) -> str:
        if not 1 <= version <= len(self.models.get(name, [])):
            raise KeyError(f"{name} has no version {version}")
        return self.models[name][version - 1]


if __name__ == "__main__":
    import tempfile
    f = Path(tempfile.mkdtemp()) / "runs.jsonl"
    sweep(f, LRS)
    for r in read_runs(f):
        print(f"lr={r['params']['lr']:<5} loss={r['metrics']['loss']:.4g}")
    print("best:", best_run(f)["params"], [Registry().add("clf", b) for b in (b"A",)])
