# 레슨 05/04 그림: 에피소드별 걸음 수와 무작위 걷기 기준선, 그리고 학습된 Q 값이 gamma 의 거듭제곱을 따르는 모습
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

BLUE, ORANGE = "#0072B2", "#D55E00"


def main():
    hist = m.train()
    steps = [h[1] for h in hist]
    Q = hist[-1][0]
    walk = m.random_walk_steps()
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 5.4))
    a1.plot(range(1, 41), steps[:40], color=BLUE, lw=3, marker="o", ms=6)
    a1.axhline(walk, color=ORANGE, ls="--", lw=2, label=f"random walk, {walk:.0f} steps")
    a1.axhline(m.GOAL, color="black", ls=":", lw=2, label=f"shortest walk, {m.GOAL} steps")
    a1.set_xlabel("episode")
    a1.set_ylabel("steps to reach the goal")
    a1.set_title("Episodes shrink toward the shortest walk")
    a1.legend(loc="center right", fontsize=12)
    cells = np.arange(m.GOAL)
    a2.bar(cells, Q[: m.GOAL, 1], color=BLUE, width=0.55, label="learned Q of moving right")
    a2.plot(cells, 0.9 ** (m.GOAL - 1 - cells), color=ORANGE, marker="D", ms=11, ls="", label="0.9 to the power of steps left")
    a2.set_xlabel("cell (the goal is cell 5)")
    a2.set_ylabel("value")
    a2.set_ylim(0, 1.25)
    a2.set_title("Value fades by gamma per step")
    a2.legend(loc="upper left", fontsize=12)
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-steps-and-values.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
