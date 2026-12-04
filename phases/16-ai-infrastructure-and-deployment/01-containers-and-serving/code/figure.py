# 레슨 16/01 그림: 요청마다 지연이 시간에 따라 어떻게 변하는지, batch 크기별 처리량이 도착 속도 위로 올라서는 지점을 그린다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)
BLUE, ORANGE, GREEN, GREY = "#0072B2", "#D55E00", "#009E73", "#555555"


def main():
    a = m.arrivals()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5.4))
    for name, kw, c in (("one by one", dict(max_batch=1, max_wait=0), ORANGE), ("batch of 8", dict(max_batch=8, max_wait=10), BLUE),
                        ("two replicas", dict(max_batch=1, max_wait=0, replicas=2), GREEN)):
        ax1.plot([t / 1000 for t in a], m.simulate(a, **kw)[0], color=c, lw=2, label=name)
    ax1.set_yscale("log")
    ax1.set_xlabel("request arrival time (s)")
    ax1.set_ylabel("latency (ms, log scale)")
    ax1.set_title("One by one keeps falling behind")
    ax1.legend(frameon=False, fontsize=11)
    ns = list(range(1, 17))
    ax2.plot(ns, [n / m.cost(n) * 1000 for n in ns], color=BLUE, lw=2.5, marker="o")
    ax2.axhline(60, color=GREY, ls="--", lw=1.6)
    ax2.text(8, 63, "arrivals: 60 per second", color=GREY, fontsize=12)
    ax2.set_xlabel("requests per model call (batch size)")
    ax2.set_ylabel("requests served per second")
    ax2.set_title("A batch of 2 already keeps up")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-latency-and-throughput.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
