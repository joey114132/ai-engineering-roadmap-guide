# 레슨 03/01 그림: 이메일 0 번에서 다른 이메일까지의 거리를 표준화 전후로 비교해 가장 가까운 이웃이 바뀌는 것을 그린다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)
BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "#999999"


def main():
    fig, axes = plt.subplots(1, 2, figsize=(11, 5.2))
    for ax, A, title, unit in ((axes[0], m.X, "Raw: email 1 looks nearest", "distance in raw units"),
                               (axes[1], m.standardize(m.X), "Standardized: email 2 is nearest", "distance in standard deviations")):
        d = m.pairwise(A)[0][1:]
        near = m.nearest(A, 0)
        ax.bar(range(1, 6), d, color=[ORANGE if i == near else GREY for i in range(1, 6)])
        ax.set_xticks(range(1, 6))
        ax.set_xlabel("email number")
        ax.set_ylabel(unit)
        ax.set_title(title)
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-nearest-before-after.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
