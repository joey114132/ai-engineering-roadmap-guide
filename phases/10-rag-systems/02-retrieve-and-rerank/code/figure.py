# 레슨 10/02 그림: 정답 문서와 틀린 코드 문서가 네 단계에서 몇 등인지 선으로 이어 그린다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)
Q, D = m.QUERY, m.DOCS


def main():
    dense, bm = m.dense_rank(Q, D), m.bm25_rank(Q, D)
    fused = m.rrf([dense, bm])
    final = m.rerank(Q, D, fused[:4]) + fused[4:]
    stages = [("meaning", dense), ("keyword", bm), ("fused", fused), ("reranked", final)]
    fig, ax = plt.subplots(figsize=(9, 4.6))
    for doc, color, name in ((0, "#009E73", "doc 0: has the code E1234"), (3, "#D55E00", "doc 3: a different error code"), (6, "#999999", "doc 6: error manual")):
        ys = [r.index(doc) + 1 for _, r in stages]
        ax.plot(range(4), ys, "o-", color=color, lw=2.6, ms=9, label=name)
    ax.set_xticks(range(4), [n for n, _ in stages])
    ax.set_yticks(range(1, 5))
    ax.set_ylim(4.4, 0.6)
    ax.set_xlim(-0.3, 3.3)
    ax.set_ylabel("rank (1 is best)")
    ax.set_title("Where the right answer sits at each step")
    ax.legend(loc="lower left", fontsize=10)
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-rank-by-step.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
