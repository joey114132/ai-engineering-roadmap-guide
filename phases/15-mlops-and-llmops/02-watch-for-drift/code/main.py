# 레슨 15/02: 기준 분포와 실시간 창을 PSI 로 비교해 drift 경보를 내고, 단계별 시간을 남기는 span 을 만든다
import bisect
import math
import random
import time
from contextlib import contextmanager

THRESHOLD = 0.2   # alert when PSI passes this; a choice made for this lesson, tune it on your own data
SHIFT_AT = 5      # the live mean starts to move at this window


def psi(ref: list[float], live: list[float], bins: int = 10) -> float:
    """Population Stability Index: sum of (live share - ref share) * ln(live share / ref share) per bin."""
    s = sorted(ref)
    cuts = [s[len(s) * i // bins] for i in range(1, bins)]  # bin edges from the reference's deciles

    def shares(xs):
        counts = [0] * bins
        for x in xs:
            counts[bisect.bisect(cuts, x)] += 1  # values past the edges land in the outer bins
        return [max(c / len(xs), 1e-4) for c in counts]  # a floor keeps an empty bin from breaking the log

    return sum((q - p) * math.log(q / p) for p, q in zip(shares(ref), shares(live)))


def make_stream(seed: int = 0, windows: int = 12, size: int = 300, step: float = 0.3):
    """Training-time data N(0,1), then live windows whose mean moves up by `step` from window SHIFT_AT."""
    rng = random.Random(seed)
    ref = [rng.gauss(0, 1) for _ in range(2000)]
    live = [[rng.gauss(max(0, w - SHIFT_AT + 1) * step, 1) for _ in range(size)] for w in range(windows)]
    return ref, live


def watch(ref, windows, threshold: float = THRESHOLD) -> list[dict]:
    """One row per live window: its PSI against the reference and whether it is over the threshold."""
    rows = []
    for i, w in enumerate(windows):
        score = psi(ref, w)
        rows.append({"window": i, "psi": score, "alert": score > threshold})
    return rows


@contextmanager
def span(log: list, name: str):
    """Time one step of a request and append {span, ms} to the log, even when the step raises."""
    t = time.perf_counter()
    try:
        yield
    finally:
        log.append({"span": name, "ms": (time.perf_counter() - t) * 1000})


if __name__ == "__main__":
    ref, windows = make_stream()
    for r in watch(ref, windows):
        print(f"window {r['window']:2d}  psi={r['psi']:.3f}  {'ALERT' if r['alert'] else ''}")
