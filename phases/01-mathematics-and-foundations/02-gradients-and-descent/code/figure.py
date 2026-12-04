# 레슨 01/02 그림: 학습률 네 가지로 내려갈 때 걸음마다 손실이 어떻게 변하는지 PNG 한 장으로 만든다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

BLUE, ORANGE, GREY, GREEN = "#0072B2", "#D55E00", "#555555", "#009E73"


def main():
    fig, ax = plt.subplots(figsize=(10, 5.4))
    for lr, color, ls in ((0.01, GREY, "-"), (0.1, GREEN, "-"), (0.24, BLUE, "-"), (0.3, ORANGE, "-")):
        path = m.descend([-2.0, 1.5], lr, 40)
        ax.semilogy(range(41), [max(m.f(p), 1e-12) for p in path], color=color, ls=ls, lw=2.4, label=f"lr {lr}")
    ax.set_ylim(1e-12, 1e12)
    ax.set_xlabel("step")
    ax.set_ylabel("loss (log scale)")
    ax.set_title(f"Loss falls below the limit lr {m.lr_limit():g} and blows up above it")
    ax.legend()
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-loss-by-rate.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
