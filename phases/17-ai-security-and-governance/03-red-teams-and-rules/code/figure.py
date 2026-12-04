# 레슨 17/03 그림: 그룹별 정확도와 전체 평균을 막대 PNG 한 장으로 그려 평균이 약한 그룹을 가리는 것을 보인다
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
    recs = m.records()
    acc = m.by_group(recs)
    overall = sum(ok for _, ok in recs) / len(recs)
    worst = min(acc, key=acc.get)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars = ax.bar([f"{g} (n={m.GROUPS[g][0]})" for g in acc], list(acc.values()), color=[ORANGE if g == worst else BLUE for g in acc])
    ax.bar_label(bars, labels=[f"{v:.2f}" for v in acc.values()], fontsize=14, label_type="edge", padding=-28, color="white")
    ax.axhline(overall, color=GREY, ls="--", lw=1.5)
    ax.text(2.45, overall + 0.01, f"overall {overall:.2f}", ha="right", color=GREY, fontsize=12)
    ax.set_ylim(0.5, 1.05)
    ax.set_ylabel("accuracy")
    ax.set_title("The average hides the weak group", color=GREY)
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-group-accuracy.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
