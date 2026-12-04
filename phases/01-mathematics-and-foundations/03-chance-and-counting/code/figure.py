# 레슨 01/03 그림: 스팸 비율과 필터의 오탐률에 따라 "걸러진 메일이 스팸일 확률"이 어떻게 달라지는지 PNG 한 장으로 만든다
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
    priors = np.linspace(0.001, 0.5, 200)
    fig, ax = plt.subplots(figsize=(10, 5.4))
    for fpr, color in ((0.05, ORANGE), (0.005, BLUE)):
        ax.plot(priors * 100, [m.bayes(p, 0.99, fpr) * 100 for p in priors], color=color, lw=2.6, label=f"filter flags {fpr * 100:g}% of good mail")
    ax.plot([2], [m.bayes(0.02, 0.99, 0.05) * 100], "o", color=GREY, ms=10)
    ax.annotate("2% spam: only 29% of flagged mail is spam", (2, m.bayes(0.02, 0.99, 0.05) * 100), (8, 18), color=GREY, fontsize=12, arrowprops=dict(arrowstyle="->", color=GREY))
    ax.set_xlabel("share of all mail that is spam (%)")
    ax.set_ylabel("flagged mail that is spam (%)")
    ax.set_title("A rare event makes even a good test mostly wrong")
    ax.legend(loc="lower right")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-flagged-share.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
