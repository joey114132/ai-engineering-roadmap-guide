# 레슨 05/02 그림: 군집 수에 따른 총 거리의 팔꿈치 곡선과 PCA 방향별 분산 비율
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
    X, _ = m.make_groups()
    ks = list(range(1, 7))
    e = m.elbow(X, ks)
    _, ratio = m.pca(m.make_plane(), 3)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 5.4))
    a1.plot(ks, e, color=BLUE, lw=3, marker="o", ms=9)
    a1.plot([3], [e[2]], color=ORANGE, marker="o", ms=16, ls="")
    a1.annotate("bend at 3 groups", (3, e[2]), (3.6, e[1] * 0.85), fontsize=14, arrowprops={"arrowstyle": "->"})
    a1.set_xlabel("number of groups k")
    a1.set_ylabel("total squared distance")
    a1.set_title("Distance stops dropping fast after k = 3")
    a2.bar(["1st", "2nd", "3rd"], ratio, color=[BLUE, BLUE, ORANGE], width=0.55)
    for i, r in enumerate(ratio):
        a2.text(i, r + 0.02, f"{r:.1%}", ha="center", fontsize=14)
    a2.set_ylim(0, 1)
    a2.set_xlabel("direction, longest first")
    a2.set_ylabel("share of the spread")
    a2.set_title("Two directions hold almost everything")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-elbow-and-pca.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
