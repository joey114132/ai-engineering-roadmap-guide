# 레슨 07/01 그림: 병합 횟수에 따라 줄어드는 말뭉치 토큰 수와, 같이 나오는 낱말로 만든 2차원 임베딩 지도를 나란히 그린다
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
    sizes = [m.corpus_tokens(m.WORDS, m.learn_bpe(m.WORDS, n)) for n in range(0, 8)]
    a1.plot(range(8), sizes, "o-", color=BLUE, lw=2.4)
    a1.set_xlabel("number of merges")
    a1.set_ylabel("tokens needed for the corpus")
    a1.set_title("Each merge shortens the text")
    vocab, E = m.embed(m.SENTENCES)
    for group, c, dx in ((m.ANIMALS, BLUE, -70), (m.FOODS, ORANGE, 45)):
        pts = sorted(group, key=lambda w: E[vocab.index(w)][1])
        for k, w in enumerate(pts):  # fan the labels out so close points stay readable
            x, y = E[vocab.index(w)]
            a2.scatter(x, y, s=120, color=c, zorder=3)
            a2.annotate(w, (x, y), textcoords="offset points", xytext=(dx, -30 + 20 * k), fontsize=12, color=c,
                        arrowprops=dict(arrowstyle="-", color=c, lw=1))
    a2.margins(0.25)
    a2.set_xlabel("embedding axis 1")
    a2.set_ylabel("embedding axis 2")
    a2.set_title("Words used alike land close together")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-merges-and-map.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
