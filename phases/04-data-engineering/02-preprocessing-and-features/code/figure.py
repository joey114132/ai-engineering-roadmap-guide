# 레슨 04/02 그림: 같은 12행에서 학습/시험 나이 분포와, 통계를 어디서 배우느냐에 따른 시험 평균 차이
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
    tr, te = m.split(len(m.AGE))
    p = m.fit_numeric(m.AGE[tr])
    honest, leaky = m.leak_gap(m.AGE, tr, te)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5.4), gridspec_kw={"width_ratios": [1.4, 1]})
    for idx, color, name, y in ((tr, BLUE, "train", 1), (te, ORANGE, "test", 0)):
        x = m.AGE[idx]
        ax1.scatter(x[~np.isnan(x)], [y] * int((~np.isnan(x)).sum()), s=110, color=color)
        ax1.text(66, y, name, color=color, va="center", fontsize=14)
    ax1.axvline(p["mean"], color=GREY, ls="--", lw=1.5)
    ax1.text(p["mean"] + 0.6, 1.45, f"train mean {p['mean']:.0f}", color=GREY, fontsize=12)
    ax1.set_xlim(25, 72)
    ax1.set_ylim(-0.6, 1.8)
    ax1.set_yticks([])
    ax1.set_xlabel("age (years), rows with a gap not shown")
    ax1.set_title("All test rows sit below the train mean")
    ax2.bar(["train statistics\n(honest)", "all rows\n(leaky)"], [honest, leaky], color=[BLUE, ORANGE], width=0.55)
    for i, v in enumerate((honest, leaky)):
        ax2.text(i, v + 0.12, f"{v:.2f}", ha="center", va="bottom", color="white", fontsize=14, weight="bold")
    ax2.axhline(0, color=GREY, lw=1)
    ax2.set_ylim(-2.4, 0.3)
    ax2.set_ylabel("mean of scaled test ages")
    ax2.set_title("Leaking hides how far test is from train")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-leak-gap.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
