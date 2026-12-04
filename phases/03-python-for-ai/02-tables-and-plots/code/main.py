# 레슨 03/02: CSV 표를 열 배열로 읽고 모델별로 묶어서 평균이 같아도 분포가 다른 두 모델을 그림이 어떻게 갈라 보이는지 확인한다
import csv
import io

import numpy as np

# the accuracy of two models over repeated runs; one run of B has no score
CSV = """run,model,acc
1,A,0.77
2,B,0.60
3,A,0.79
4,B,0.98
5,A,0.80
6,B,0.62
7,A,0.81
8,B,0.97
9,A,0.82
10,B,0.61
11,A,0.80
12,B,0.99
13,A,0.79
14,B,0.63
15,A,0.82
16,B,1.00
17,B,"""


def read_table(text: str) -> dict[str, np.ndarray]:
    """One array per column. A column of numbers becomes floats with NaN for empty cells; anything else stays text."""
    rows = list(csv.DictReader(io.StringIO(text)))
    out = {}
    for name in rows[0]:
        cells = [r[name] for r in rows]
        try:
            out[name] = np.array([float(c) if c else np.nan for c in cells])
        except ValueError:
            out[name] = np.array(cells)
    return out


def where(t: dict[str, np.ndarray], mask: np.ndarray) -> dict[str, np.ndarray]:
    return {k: v[mask] for k, v in t.items()}


def group(t: dict[str, np.ndarray], by: str, col: str) -> dict[str, np.ndarray]:
    """The values of col for each key of `by`, with empty cells left out."""
    vals = t[col]
    return {str(k): vals[(t[by] == k) & ~np.isnan(vals)] for k in sorted(set(t[by]))}


def summary(v: np.ndarray) -> tuple[float, float, float, float]:
    """(mean, spread, smallest, largest)."""
    if len(v) == 0:
        raise ValueError("no values to summarize")
    return float(v.mean()), float(v.std()), float(v.min()), float(v.max())


def biggest_gap(v: np.ndarray) -> float:
    """The widest hole between neighbouring sorted values. Two clusters leave a big one."""
    return float(np.diff(np.sort(v)).max())


def counts(v: np.ndarray, lo: float = 0.6, hi: float = 1.0, bins: int = 8) -> np.ndarray:
    """How many values fall in each equal-width bin: the numbers behind a histogram."""
    return np.histogram(v, bins=bins, range=(lo, hi))[0]


if __name__ == "__main__":
    for name, v in group(read_table(CSV), "model", "acc").items():
        print(name, "mean %.2f spread %.3f biggest gap %.2f" % (summary(v)[0], summary(v)[1], biggest_gap(v)), counts(v))
