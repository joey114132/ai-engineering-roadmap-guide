# 레슨 18/03 그림: 과제 여섯 개가 몇 번째 시도에서 통과했는지(또는 세 번 다 실패했는지)를 막대 PNG 한 장으로 그린다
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
    runs = m.run_all()
    names = list(runs)
    used = [len(r) for r in runs.values()]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars = ax.bar(names, used, color=[BLUE if any(r) else ORANGE for r in runs.values()])
    ax.bar_label(bars, labels=[f"{n} try" if any(r) else "failed" for n, r in zip(used, runs.values())], fontsize=12)
    ax.set_ylim(0, 3.7)
    ax.set_yticks([1, 2, 3])
    ax.set_ylabel("attempts used (3 allowed)")
    p1, p3 = sum(r[0] for r in runs.values()), sum(any(r) for r in runs.values())
    ax.set_title(f"pass@1 is {p1} of {len(runs)}; pass@3 is {p3} of {len(runs)}", color=GREY)
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-attempts-per-task.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
