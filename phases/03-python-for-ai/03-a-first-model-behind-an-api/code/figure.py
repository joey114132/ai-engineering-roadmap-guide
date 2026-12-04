# 레슨 03/03 그림: 학습 중 loss 가 줄어드는 모습과 링크 수에 따라 스팸 확률이 오르는 모습을 PNG 한 장에 그린다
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
    w, b, losses = np.zeros(2), 0.0, []
    for _ in range(501):
        losses.append(m.loss(w, b, m.X, m.Y))
        gw, gb = m.grad(w, b, m.X, m.Y)
        w, b = w - 0.5 * gw, b - 0.5 * gb
    model = m.train(m.X, m.Y)
    fig, axes = plt.subplots(1, 2, figsize=(11, 5.2))
    axes[0].plot(losses, color=BLUE, lw=3)
    axes[0].set_xlabel("training step")
    axes[0].set_ylabel("loss")
    axes[0].set_title(f"Training: loss {losses[0]:.2f} to {losses[-1]:.2f}")
    ks = np.linspace(0, 8, 81)
    axes[1].plot(ks, [m.predict(model, [k, 1]) for k in ks], color=ORANGE, lw=3)
    axes[1].axhline(0.5, color="#999999", ls="--", lw=2, label="label flips to spam")
    axes[1].set_xlabel("links in the email (1 exclamation mark)")
    axes[1].set_ylabel("spam probability")
    axes[1].set_title("Serving: more links, higher probability")
    axes[1].legend(loc="lower right")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-train-and-serve.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
