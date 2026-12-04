# 레슨 04/02: numpy 로 만든 전처리(결측 채우기, 스케일, 원-핫, 파생 특성)와 학습 구간 통계 규칙
import numpy as np

AGE = np.array([34, np.nan, 29, 41, 52, 38, 45, 31, 58, 36, np.nan, 47.0])
CITY = ["Seoul", "Busan", None, "Seoul", "Busan", "Seoul", "Daegu", "Seoul", "Busan", "Seoul", "Daegu", "Seoul"]
FLAG_AT = 45  # engineered column: is the person this old or older?


def split(n: int, test_frac: float = 0.25, seed: int = 0):
    """Shuffle row numbers with a seed, give the first share to the test set."""
    idx = np.random.default_rng(seed).permutation(n)
    k = round(n * test_frac)
    return idx[k:], idx[:k]


def fit_numeric(x: np.ndarray) -> dict:
    """Learn the median, mean and spread from these rows only."""
    med = np.nanmedian(x)
    filled = np.where(np.isnan(x), med, x)
    return {"median": med, "mean": filled.mean(), "std": filled.std()}


def apply_numeric(p: dict, x: np.ndarray) -> np.ndarray:
    return (np.where(np.isnan(x), p["median"], x) - p["mean"]) / p["std"]


def fit_preprocessor(age: np.ndarray, city) -> dict:
    known = [c for c in city if c is not None]
    cats = sorted(set(known))
    mode = max(cats, key=known.count)  # the most common name fills a missing city
    return {**fit_numeric(age), "cats": cats, "mode": mode}


def transform(p: dict, age: np.ndarray, city) -> np.ndarray:
    """Columns: scaled age, one column per train city, age-flag. An unseen city is all zeros."""
    z = apply_numeric(p, age)
    hot = np.array([[float((p["mode"] if c is None else c) == k) for k in p["cats"]] for c in city])
    flag = (np.where(np.isnan(age), p["median"], age) >= FLAG_AT).astype(float)
    return np.column_stack([z, hot, flag])


def leak_gap(age: np.ndarray, train, test):
    """Mean of the scaled test ages: honest (train statistics) and leaky (statistics from every row)."""
    honest = apply_numeric(fit_numeric(age[train]), age[test]).mean()
    leaky = apply_numeric(fit_numeric(age), age[test]).mean()
    return float(honest), float(leaky)


if __name__ == "__main__":
    tr, te = split(len(AGE))
    city = np.array(CITY, dtype=object)
    p = fit_preprocessor(AGE[tr], city[tr])
    print("train median", p["median"], "mean", round(p["mean"], 2), "std", round(p["std"], 2), p["cats"])
    print(transform(p, AGE[te], city[te]).round(2))
    print("test mean honest %.2f leaky %.2f" % leak_gap(AGE, tr, te))
