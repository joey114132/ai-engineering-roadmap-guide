# 레슨 07/02 그림: 스케일에 따른 어텐션 가중치 모양과, sqrt(d)로 나눌 때 점수 분산이 1 근처로 유지되는 것을 그린다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)
BLUE, ORANGE, GREEN = "#0072B2", "#D55E00", "#009E73"


def main():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 5))
    x = np.arange(len(m.WORDS))
    for k, (s, c) in enumerate(((1, BLUE), (3, ORANGE), (20, GREEN))):
        w = m.attention(m.query(0)[None], m.K, m.K, scale=s)[1][0]
        a1.bar(x + (k - 1) * 0.27, w, 0.27, color=c, label=f"scale {s}")
    a1.set_xticks(x, m.WORDS)
    a1.set_ylabel("attention weight")
    a1.set_title("Query points at cat: larger scale, sharper focus")
    a1.legend()
    rng = np.random.default_rng(0)
    dims = [4, 16, 64, 256]
    raw = [((rng.normal(size=(4000, d)) * rng.normal(size=(4000, d))).sum(1)).var() for d in dims]
    a2.plot(dims, raw, "o-", color=ORANGE, lw=2.4, label="raw score")
    a2.plot(dims, [r / d for r, d in zip(raw, dims)], "o-", color=BLUE, lw=2.4, label="divided by sqrt(d)")
    a2.set_xscale("log")
    a2.set_yscale("log")
    a2.set_xlabel("vector size d")
    a2.set_ylabel("variance of the score")
    a2.set_title("Without scaling, scores grow with d")
    a2.legend()
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-scale-and-variance.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out, [round(float(r), 1) for r in raw])


if __name__ == "__main__":
    main()
