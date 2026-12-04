# 레슨 04/01 그림: 정리 단계마다 행 수, 결측 나이, 도시 철자 수가 어떻게 변하는지 선 그래프로 만든다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "#555555"


def main():
    ms = [m.metrics(s) for s in m.stages(m.RAW)]
    labels = ["raw", "no repeats", "numbers", "sane ages", "one spelling"]
    fig, ax = plt.subplots(figsize=(10, 5.2))
    for key, name, color, dy in (("rows", "rows", GREY, 0.25), ("missing_ages", "missing ages", ORANGE, 0.25),
                                 ("spellings", "city spellings", BLUE, 0.25)):
        ys = [x[key] for x in ms]
        ax.plot(labels, ys, marker="o", lw=2.5, color=color)
        ax.text(4.08, ys[-1], f"{name}: {ys[-1]}", color=color, va="center", fontsize=13)
    ax.set_xlim(-0.2, 5.6)
    ax.set_ylim(-0.4, 6.8)
    ax.set_xlabel("cleaning step applied (left to right)")
    ax.set_ylabel("count in the table")
    ax.set_title("Cleaning reveals missing ages that were hiding as text")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-counts-by-step.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
