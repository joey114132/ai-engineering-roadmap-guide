# 레슨 08/01 그림: 온도가 다음 단어 확률을 어떻게 바꾸는지 PNG 한 장으로 만든다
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
    z = m.next_logits("the")
    words = [w for w, s in zip(m.VOCAB, z) if s > float("-inf")]
    zz = [s for s in z if s > float("-inf")]
    fig, axes = plt.subplots(1, 3, figsize=(12, 4.6), sharey=True)
    for ax, T in zip(axes, (0.3, 1.0, 3.0)):
        p = m.softmax(zz, T)
        ax.bar(words, p, color=[ORANGE if x == max(p) else BLUE for x in p])
        ax.set_title(f"temperature {T}")
        ax.set_xlabel("next word after 'the'")
        ax.set_ylim(0, 0.62)
    axes[0].set_ylabel("probability")
    fig.suptitle("A low temperature piles probability on the likeliest words", fontsize=15)
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-temperature.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
