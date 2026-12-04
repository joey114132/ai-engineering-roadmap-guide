# 레슨 09/01 그림: p 에 따라 남는 낱말 수(뾰족한 분포와 평평한 분포)와 탐욕 대 샘플링의 반복률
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
BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "#555555"


def main():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 5), gridspec_kw={"width_ratios": [1.4, 1]})
    ps = np.linspace(0.05, 1.0, 96)
    for T, c, lab in ((0.5, ORANGE, "sharp (temperature 0.5)"), (2.0, BLUE, "flat (temperature 2)")):
        pr = m.softmax(m.LOGITS, T)
        a1.step(ps, [m.n_kept(m.top_p(pr, p)) for p in ps], where="post", color=c, lw=2.5, label=lab)
    a1.axhline(3, color=GREY, ls="--", lw=1.5)
    a1.text(0.06, 3.15, "top-k 3 always keeps 3", color=GREY, fontsize=12)
    a1.set_xlabel("p in top-p")
    a1.set_ylabel("words kept out of 8")
    a1.set_title("Top-p keeps few words when the model is sure")
    a1.legend(loc="lower right")
    runs = {"greedy": [m.repeat_rate(m.generate(30, greedy=True))],
            "top-p 0.9": [m.repeat_rate(m.generate(30, p=0.9, seed=s)) for s in range(20)],
            "top-p 0.9, T=2": [m.repeat_rate(m.generate(30, T=2.0, p=0.9, seed=s)) for s in range(20)]}
    a2.bar(list(runs), [np.mean(v) for v in runs.values()], color=[ORANGE, BLUE, BLUE])
    a2.set_ylabel("share of word pairs repeated")
    a2.set_ylim(0, 1)
    a2.set_title("Greedy loops, sampling varies")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-cutoff-and-repeats.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out, {k: round(float(np.mean(v)), 2) for k, v in runs.items()})


if __name__ == "__main__":
    main()
