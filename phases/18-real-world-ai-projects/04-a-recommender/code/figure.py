# 레슨 18/04 그림: 추천 목록 길이 5 와 10 과 20 에서 인기 순위와 아이템 유사도와 SVD 의 적중률을 묶음 막대 PNG 한 장으로 그린다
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
GREY, BLUE, ORANGE = "#777777", "#0072B2", "#D55E00"


def main():
    train, held = m.split(m.make_likes())
    ks = (5, 10, 20)
    methods = (("popularity", m.popularity, GREY), ("item-item", m.item_item, BLUE), ("plain SVD", m.svd, ORANGE))
    x = np.arange(len(ks))
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for i, (name, f, color) in enumerate(methods):
        vals = [m.hit_rate(f(train), train, held, k) for k in ks]
        bars = ax.bar(x + (i - 1) * 0.27, vals, 0.26, color=color, label=name)
        ax.bar_label(bars, labels=[f"{v:.2f}" for v in vals], fontsize=10)
    ax.set_xticks(x, [f"top {k}" for k in ks])
    ax.set_ylim(0, 1.0)
    ax.set_ylabel("hit rate on hidden items")
    ax.set_title("Item-item leads from top 10; at top 5 it only ties", color="#555555")
    ax.legend(loc="upper left")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-hit-rate-by-method.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
