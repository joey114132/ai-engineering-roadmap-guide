# 레슨 06/02 그림: 같은 이미지가 합성곱과 풀링을 지나며 어떻게 바뀌는지 세 칸 히트맵으로 그린다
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


def main():
    out = m.conv2d(m.IMG, m.V)
    fig, axes = plt.subplots(1, 3, figsize=(11, 4.6))
    for ax, data, title, cmap, lim in (
        (axes[0], m.IMG, "Image: a bright square", "gray", (0, 1)),
        (axes[1], out, "Edge map: left +, right -", "RdBu_r", (-3, 3)),
        (axes[2], m.max_pool(out), "After pooling: smaller", "RdBu_r", (-3, 3)),
    ):
        ax.imshow(data, cmap=cmap, vmin=lim[0], vmax=lim[1])
        ax.set_title(title, fontsize=13)
        ax.set_xlabel("column")
        ax.set_ylabel("row")
        ax.set_xticks(range(data.shape[1]))
        ax.set_yticks(range(data.shape[0]))
        for (i, j), v in np.ndenumerate(data):
            dark = v < 1 if cmap == "gray" else abs(v) >= 2
            ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=10, color="white" if dark else "black")
    fig.suptitle("The edge kernel lights up the two vertical sides of the square")
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    fig.subplots_adjust(bottom=0.15)
    out_p = HERE.parent / "assets" / "fig-feature-maps.png"
    out_p.parent.mkdir(exist_ok=True)
    fig.savefig(out_p, dpi=100)
    print(out_p)


if __name__ == "__main__":
    main()
