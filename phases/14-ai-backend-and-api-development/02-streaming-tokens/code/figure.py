# 레슨 14/02 그림: 답이 길어질수록 통째로 기다리는 시간은 늘지만 스트리밍의 첫 토큰 대기는 그대로다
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
    ns = [10, 20, 50, 100]
    fig, ax = plt.subplots(figsize=(8, 4.6))
    ax.plot(ns, [m.timeline(n, 0.3, 0.05)[1] for n in ns], "o-", color=ORANGE, linewidth=2.5, label="wait for the whole answer")
    ax.plot(ns, [m.timeline(n, 0.3, 0.05)[0] for n in ns], "o-", color=BLUE, linewidth=2.5, label="streaming: first token")
    for n in ns:
        ax.annotate(f"{m.timeline(n, 0.3, 0.05)[1]:.2f}", (n, m.timeline(n, 0.3, 0.05)[1]), textcoords="offset points", xytext=(0, 9), ha="center", fontsize=11, color=ORANGE)
    ax.annotate("0.35", (ns[-1], 0.35), textcoords="offset points", xytext=(0, 10), ha="center", fontsize=11, color=BLUE)
    ax.set_xticks(ns)
    ax.set_ylim(0, 6.2)
    ax.set_xlabel("tokens in the answer (0.05 s each, 0.3 s before the first)")
    ax.set_ylabel("seconds until the reader sees text")
    ax.set_title("Streaming keeps the first wait short")
    ax.grid(alpha=0.3)
    ax.legend(loc="upper left")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-first-token-wait.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
