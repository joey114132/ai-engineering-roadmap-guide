# 레슨 02/02 그림: 레이블마다 리뷰 개수와 평균 낱말 수를 GROUP BY 결과로 막대 두 개에 그린다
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
    stats = m.group_stats(m.join(m.SAMPLES, m.LABELS, "label_id"), "name", "words")
    names = list(stats)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 5.2))
    a1.bar(names, [stats[k][0] for k in names], color=BLUE)
    a2.bar(names, [stats[k][1] for k in names], color=ORANGE)
    for ax, i, fmt in ((a1, 0, "{:.0f}"), (a2, 1, "{:.1f}")):
        for x, k in enumerate(names):
            ax.text(x, stats[k][i], fmt.format(stats[k][i]), ha="center", va="bottom", fontsize=13)
        ax.set_ylim(0, max(stats[k][i] for k in names) * 1.2)
    a1.set_ylabel("reviews (COUNT)")
    a1.set_title("Positive reviews are the most common")
    a2.set_ylabel("words per review (AVG)")
    a2.set_title("Negative reviews run the longest")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-group-by-label.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
