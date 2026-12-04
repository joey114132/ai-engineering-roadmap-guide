# 레슨 14/03 그림: 작업자가 3번 작업을 쥔 채 죽었을 때 메모리 큐와 데이터베이스 큐가 끝낸 작업과 잃은 작업의 수
import importlib.util
import pathlib
import tempfile

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)
GREEN, RED = "#009E73", "#D55E00"


def main():
    with tempfile.TemporaryDirectory() as d:
        mem, counts, _ = m.simulate(d + "/q.db")
    done = [mem, counts.get("done", 0)]
    lost = [6 - x for x in done]
    fig, ax = plt.subplots(figsize=(8, 4.2))
    names = ["queue in memory", "queue in a database"]
    ax.barh(names, done, color=GREEN, label="finished")
    ax.barh(names, lost, left=done, color=RED, label="lost")
    for i, (a, b) in enumerate(zip(done, lost)):
        ax.text(a / 2, i, f"{a} finished", ha="center", va="center", color="white", fontsize=13)
        if b:
            ax.text(a + b / 2, i, f"{b} lost", ha="center", va="center", color="white", fontsize=13)
    ax.set_xlim(0, 6)
    ax.set_xlabel("jobs out of 6, after the worker dies holding job 3")
    ax.set_title("A restart keeps what is written down")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=2, frameon=False)
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-crash-survival.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
