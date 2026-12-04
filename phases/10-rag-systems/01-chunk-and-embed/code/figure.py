# 레슨 10/01 그림: 두 청크 방식에서 청크마다 질문과의 코사인 점수를 막대로 비교한다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)
T = m.clean(m.RAW)
BLUE, GREEN, GREY = "#0072B2", "#009E73", "#999999"


def main():
    q = m.embed(m.QUERY)
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.4), sharey=True)
    for ax, (name, ch) in zip(axes, (("Fixed size", m.fixed_chunks(T, m.SIZE, m.OVERLAP)), ("Whole sentences", m.sentence_chunks(T, m.SIZE)))):
        sc = [m.cosine(q, m.embed(T[s:e])) for s, e in ch]
        ax.bar(range(1, len(ch) + 1), sc, color=[GREEN if x == max(sc) else GREY for x in sc])
        ax.set_title(f"{name}: {m.cut_count(T, ch)} sentences cut")
        ax.set_xlabel("chunk number")
        ax.set_xticks(range(1, len(ch) + 1))
        for i, x in enumerate(sc, 1):
            ax.text(i, x + 0.01, f"{x:.2f}", ha="center", fontsize=11)
    axes[0].set_ylabel("cosine score against the question")
    axes[0].set_ylim(0, 0.9)
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-chunk-scores.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
