# 레슨 11/01 그림: 정상 실행과 멈추지 않는 모델의 실행을 단계별 칸으로 나란히 그려 단계 제한의 효과를 보인다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)
GREEN, BLUE, RED = "#009E73", "#0072B2", "#D55E00"


def cells(model, limit):
    log = []
    r = m.run(m.TASK, model, max_steps=limit, log=log)
    out = [(f"{x['tool']}\n({x['args']['city']})", BLUE) for x in log]
    out.append(("final answer", GREEN) if not r["stopped"] else ("step limit\nstops it", RED))
    return out


def main():
    fig, ax = plt.subplots(figsize=(10, 3.8))
    ax.set_xlim(-0.2, 6.9)
    ax.set_ylim(-0.4, 3.4)
    ax.axis("off")
    for y, (name, model, limit) in zip((2.0, 0.3), (("scripted model", m.scripted_model, 6), ("model that never stops", m.stuck_model, 4))):
        ax.text(0, y + 1.0, name, fontsize=12.5, va="center")
        for i, (label, col) in enumerate(cells(model, limit)):
            ax.add_patch(Rectangle((i * 1.35, y), 1.25, 0.8, fc=col, ec="white"))
            ax.text(i * 1.35 + 0.625, y + 0.4, label, ha="center", va="center", color="white", fontsize=10.5)
            ax.text(i * 1.35 + 0.625, y - 0.15, "" if col == RED else f"step {i + 1}", ha="center", fontsize=10)
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-runs.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
