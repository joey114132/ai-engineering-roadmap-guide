# 레슨 07/03 그림: 시험 티켓마다 모델이 정답 쪽에 준 확률과, 드문 낱말일수록 높은 idf 가중치를 나란히 그린다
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
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 5))
    clf = m.train(m.TRAIN)
    p = [m.probs(clf, t.split())[y] for t, y in m.TEST]
    cols = [BLUE if y == "billing" else ORANGE for _, y in m.TEST]
    a1.barh(range(len(p)), p, color=cols)
    a1.set_yticks(range(len(p)), [t for t, _ in m.TEST], fontsize=9)
    a1.invert_yaxis()
    a1.set_xlim(0, 1)
    a1.axvline(0.5, color="grey", ls="--", lw=1)
    a1.set_xlabel("chance given to the true label")
    a1.set_title("Every held-out ticket lands on its true side")
    w = m.idf(m.DOCS)
    words = ["the", "a", "page", "refund"]
    a2.bar(words, [w[x] for x in words], color=BLUE)
    a2.set_ylabel("idf weight")
    a2.set_title("Rare words weigh more")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-probability-and-idf.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out, [round(x, 2) for x in p], {x: round(w[x], 2) for x in words})


if __name__ == "__main__":
    main()
