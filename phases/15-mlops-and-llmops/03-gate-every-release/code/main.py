# 레슨 15/03: 골든 세트로 후보 모델을 기준 모델과 비교하고 전체와 구간별 문턱을 어기면 막는 릴리스 gate
import random

SLICES = ("common", "rare")


def make_rows(seed: int = 0, n_common: int = 320, n_rare: int = 80) -> list[tuple[float, str, int]]:
    """A fixed golden set of (feature, slice, label). Rare inputs sit higher, so they need a higher cut."""
    rng = random.Random(seed)
    rows = []
    for name, n, shift in (("common", n_common, 0.0), ("rare", n_rare, 1.6)):
        for _ in range(n):
            y = rng.randint(0, 1)
            rows.append((rng.gauss((1 if y else -1) + shift, 1), name, y))
    return rows


def threshold_model(t_common: float, t_rare: float):
    """Predict 1 when the feature is above the cut for its slice. A stand-in for a trained model."""
    return lambda x, s: int(x > (t_common if s == "common" else t_rare))


BASELINE = threshold_model(0.8, 0.8)  # the model in production
CANDIDATES = {
    "better on both": threshold_model(0.0, 1.0),
    "tuned for the majority": threshold_model(0.0, 0.0),
    "over-tuned": threshold_model(1.6, 1.6),
}


def accuracy(model, rows, only: str | None = None) -> float:
    rs = [r for r in rows if only in (None, r[1])]
    if not rs:
        raise ValueError("empty evaluation set")
    return sum(model(x, s) == y for x, s, y in rs) / len(rs)


def scores(model, rows) -> dict[str, float]:
    return {"overall": accuracy(model, rows), **{s: accuracy(model, rows, s) for s in SLICES}}


def gate(base, cand, rows, tol: float = 0.01, slice_tol: float = 0.03) -> list[str]:
    """Reasons to block the release: empty means pass. A small slice gets a wider tolerance because one example moves it more."""
    b, c = scores(base, rows), scores(cand, rows)
    fails = [f"overall {c['overall']:.3f} is below baseline {b['overall']:.3f}"] if c["overall"] < b["overall"] - tol else []
    return fails + [f"{s} {c[s]:.3f} is below baseline {b[s]:.3f}" for s in SLICES if c[s] < b[s] - slice_tol]


def flips(base, cand, rows) -> tuple[int, int]:
    """Examples the candidate fixed and examples it broke, on the same rows."""
    fixed = sum(base(x, s) != y and cand(x, s) == y for x, s, y in rows)
    return fixed, sum(base(x, s) == y and cand(x, s) != y for x, s, y in rows)


def run_ci(base, cand, rows) -> int:
    """What a CI job does: print the verdict, return the exit code (0 lets the release go on)."""
    fails = gate(base, cand, rows)
    print("PASS" if not fails else "BLOCKED: " + "; ".join(fails))
    return 1 if fails else 0


if __name__ == "__main__":
    rows = make_rows()
    for name, cand in CANDIDATES.items():
        print(f"{name:<24}", {k: round(v, 3) for k, v in scores(cand, rows).items()}, end="  ")
        run_ci(BASELINE, cand, rows)
