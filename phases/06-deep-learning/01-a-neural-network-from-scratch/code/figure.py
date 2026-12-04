# 레슨 06/01 그림: 학습률 세 가지에서 손실이 줄어드는 속도를 로그 축 한 장으로 비교한다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def main():
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for lr, color, name in ((0.1, "#555555", "small (0.1): slow"), (0.5, "#0072B2", "good (0.5): steady"), (60.0, "#D55E00", "huge (60): jumps")):
        _, h = m.train(m.init(), m.X, m.Y, lr=lr, steps=300)
        ax.plot(h, color=color, lw=2.2, label=name)
    ax.set_yscale("log")
    ax.set_xlabel("training step")
    ax.set_ylabel("loss (log scale)")
    ax.set_title("A good learning rate falls fast; a huge one jumps")
    ax.legend()
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-learning-rate.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
