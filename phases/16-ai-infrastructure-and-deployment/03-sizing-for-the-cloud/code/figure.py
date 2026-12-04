# 레슨 16/03 그림: 전략별 하루 비용과 놓친 요청 비율, 예약과 시간당 요금이 만나는 사용 비율을 그린다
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
    d = m.demand()
    rows = {"fixed\nat peak": m.fixed(d, 10), "fixed at\naverage": m.fixed(d, 5), "autoscale": m.autoscale(d), "reserved 2\n+ autoscale": m.autoscale(d, reserved=2)}
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5.4))
    xs = range(len(rows))
    bars = ax1.bar(xs, [r["cost"] for r in rows.values()], color=[ORANGE, GREY, BLUE, GREEN])
    for b, r in zip(bars, rows.values()):
        ax1.text(b.get_x() + b.get_width() / 2, b.get_height() + 4, f"{r['share']:.1%} dropped", ha="center", fontsize=11)
    ax1.set_xticks(list(xs), list(rows))
    ax1.set_ylabel("cost of one day (toy units)")
    ax1.set_ylim(0, 275)
    ax1.set_title("Cheapest is not best: average sizing drops 27%")
    u = [i / 20 for i in range(21)]
    ax2.plot(u, [24 * x * m.ON_DEMAND for x in u], color=ORANGE, lw=2.5, label="on demand")
    ax2.axhline(24 * m.RESERVED, color=GREEN, lw=2.5, label="reserved")
    ax2.axvline(m.breakeven(), color=GREY, ls="--", lw=1.6)
    ax2.text(m.breakeven() + 0.02, 3, "60% of the day", color=GREY, fontsize=12)
    ax2.set_xlabel("share of the day the instance is busy")
    ax2.set_ylabel("cost of one instance for a day")
    ax2.set_title("Reserve what is busy most of the day")
    ax2.legend(frameon=False, fontsize=11, loc="upper left")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-cost-and-breakeven.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
