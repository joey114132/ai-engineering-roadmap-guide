# 레슨 18/02 그림: 조각 크기 둘에서 상위 1개와 상위 3개 안에 답이 든 질문의 비율을 막대 PNG 한 장으로 만든다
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
    sizes = (80, 200)
    x = np.arange(len(sizes))
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for off, k, color in ((-0.2, 1, ORANGE), (0.2, 3, BLUE)):
        vals = [m.recall_at(s, k) for s in sizes]
        bars = ax.bar(x + off, vals, 0.38, color=color, label=f"recall at {k}")
        ax.bar_label(bars, labels=[f"{v:.2f}" for v in vals], fontsize=13)
    ax.set_xticks(x, [f"{s} characters\n{len(m.build_index(s)['items'])} chunks" for s in sizes])
    ax.set_ylim(0, 1.2)
    ax.set_ylabel("questions whose answer is retrieved")
    ax.set_title("Bigger chunks keep the answer together", color=GREY)
    ax.legend(loc="upper left")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-recall-by-chunk-size.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
