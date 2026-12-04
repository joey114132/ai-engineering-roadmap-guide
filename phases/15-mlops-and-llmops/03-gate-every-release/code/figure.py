# 레슨 15/03 그림: 기준과 후보 셋의 전체 정확도와 구간별 정확도를 막대로 나란히 그려 어느 후보가 어디서 떨어지는지 보인다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)
GREY, COLORS = "#555555", ["#999999", "#009E73", "#D55E00", "#0072B2"]


def main():
    rows = m.make_rows()
    models = {"baseline": m.BASELINE, **m.CANDIDATES}
    groups = ["overall", *m.SLICES]
    fig, ax = plt.subplots(figsize=(12, 5.4))
    w = 0.2
    for i, (name, model) in enumerate(models.items()):
        sc = m.scores(model, rows)
        xs = [g + (i - 1.5) * w for g in range(len(groups))]
        ax.bar(xs, [sc[g] for g in groups], w, color=COLORS[i], label=name)
    ax.set_xticks(range(len(groups)), groups)
    ax.set_ylim(0.5, 0.95)
    ax.set_ylabel("accuracy on the golden set")
    ax.set_title("Only one candidate holds up in every group")
    ax.legend(frameon=False, ncol=4, loc="upper center", fontsize=11)
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-scores-by-group.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
