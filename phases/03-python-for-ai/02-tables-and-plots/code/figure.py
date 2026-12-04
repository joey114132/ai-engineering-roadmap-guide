# 레슨 03/02 그림: 평균 막대는 두 모델이 같아 보이지만 모든 실행을 점으로 찍으면 B 가 위아래로 갈라진 것을 한 장에 그린다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)
BLUE, ORANGE = "#0072B2", "#D55E00"


def main():
    g = m.group(m.read_table(m.CSV), "model", "acc")
    fig, axes = plt.subplots(1, 2, figsize=(11, 5.2), sharey=True)
    for i, (k, v) in enumerate(g.items()):
        axes[0].bar(i, m.summary(v)[0], color=(BLUE, ORANGE)[i], width=0.6)
        axes[0].text(i, m.summary(v)[0] + 0.01, f"{m.summary(v)[0]:.2f}", ha="center", fontsize=13)
        xs = [i + (j - 3.5) * 0.06 for j in range(len(v))]
        axes[1].scatter(xs, sorted(v), s=90, color=(BLUE, ORANGE)[i])
    for ax, title in zip(axes, ("The mean says: the same", "Every run says: very different")):
        ax.set_xticks([0, 1], ["model A", "model B"])
        ax.set_title(title)
        ax.set_ylim(0.5, 1.05)
    axes[0].set_ylabel("accuracy")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-mean-vs-runs.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
