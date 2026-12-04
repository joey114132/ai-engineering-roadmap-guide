# 레슨 17/01 그림: 방어 단계별로 주입된 호출이 실행된 hostile 문서 수를 막대 PNG 한 장으로 만든다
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
    c = m.attack_counts()
    names = ["No defence", "Markers only", "Allowlist gate"]
    vals = [c["none"], c["markers"], c["gate"]]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars = ax.bar(names, vals, color=[ORANGE, ORANGE, BLUE])
    ax.bar_label(bars, labels=[f"{v} of {len(m.HOSTILE)}" for v in vals], fontsize=13)
    ax.set_ylim(0, len(m.HOSTILE) + 1)
    ax.set_ylabel("hostile pages that ran an injected call")
    ax.set_title("Only the gate stops injected calls", color=GREY)
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-attacks-by-defence.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
