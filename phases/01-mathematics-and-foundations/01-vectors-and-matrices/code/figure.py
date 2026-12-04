# 레슨 01/01 그림: 입력 화살표의 방향마다 행렬이 얼마나 돌리고 얼마나 늘리는지 PNG 한 장으로 만든다
import importlib.util
import math
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

A = m.A
BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "#555555"


def main():
    angles = np.arange(0, 180.5, 1.0)
    turn, stretch = [], []
    for a in np.radians(angles):
        x = [math.cos(a), math.sin(a)]
        y = m.matvec(A, x)
        d = math.degrees(math.atan2(y[1], y[0]) - a)
        turn.append((d + 90) % 180 - 90)  # a line has no direction, so fold to -90..90
        stretch.append(math.hypot(*y))
    eig = [math.degrees(math.atan2(v[1], v[0])) % 180 for _, v in m.eig2(A)]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5.4))
    for ax, ys, color, ylab, title in (
        (ax1, turn, BLUE, "degrees the arrow is turned", "Only two directions are not turned"),
        (ax2, stretch, ORANGE, "length after / length before", "Stretch is extreme at those two"),
    ):
        ax.plot(angles, ys, color=color)
        for e, (lam, _) in zip(eig, m.eig2(A)):
            ax.axvline(e, color=GREY, ls="--", lw=1.4)
            ax.text(e + 2, ax.get_ylim()[1] * 0.9 if ax is ax2 else 15, f"eigenvector\nx{lam:.0f}", color=GREY, fontsize=12)
        ax.set_xlabel("input arrow direction (degrees)")
        ax.set_ylabel(ylab)
        ax.set_title(title)
        ax.set_xticks([0, 45, 90, 135, 180])
    ax1.axhline(0, color=GREY, lw=1)
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-turn-and-stretch.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
