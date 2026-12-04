# 레슨 17/02 그림: redaction 이 여섯 줄에서 적중한 것과 오탐한 것과 놓친 것을 막대 PNG 한 장으로 만든다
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
    s = m.score()
    names = ["Hidden correctly", "Harmless text damaged", "Personal data missed"]
    vals = [s["caught"], s["false_hits"], s["missed"]]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars = ax.barh(names, vals, color=[BLUE, ORANGE, ORANGE])
    ax.bar_label(bars, fontsize=13, padding=4)
    ax.invert_yaxis()
    ax.set_xlim(0, max(vals) + 1)
    ax.set_xlabel(f"count over {len(m.LOGS)} log lines")
    ax.set_title("Patterns hide, damage and miss", color=GREY)
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-redaction-score.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
