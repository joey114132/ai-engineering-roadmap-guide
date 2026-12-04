# 레슨 05/03 그림: 차수별 훈련 오차와 교차 검증 오차(로그 축), 그리고 엿본 점수와 새 데이터 점수의 차이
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
    x, y = m.make_data()
    (xd, yd), (xt, yt) = m.split(x, y)
    tr, cv = m.sweep(xd, yd)
    d = m.pick(xd, yd)
    chosen, fresh = m.peeking_gap()
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 5.4))
    a1.semilogy(m.DEGREES, tr, color=BLUE, lw=3, marker="o", ms=8, label="training error")
    a1.semilogy(m.DEGREES, cv, color=ORANGE, lw=3, marker="o", ms=8, label="cross-validated error")
    a1.plot([d], [cv[d - 1]], marker="o", ms=18, color="none", mec="black", mew=2.5)
    a1.annotate(f"pick degree {d}", (d, cv[d - 1]), (d - 3.2, cv[d - 1] * 14), fontsize=14, arrowprops={"arrowstyle": "->"})
    a1.set_xlabel("polynomial degree (flexibility)")
    a1.set_ylabel("mean squared error (log scale)")
    a1.set_title("Training error flattens, validation turns up")
    a1.legend(loc="upper left", fontsize=12)
    a2.bar(["on the rows\nused to pick", "on fresh rows"], [chosen, fresh], color=[ORANGE, BLUE], width=0.5)
    for i, v in enumerate([chosen, fresh]):
        a2.text(i, v + 0.02, f"{v:.2f}", ha="center", fontsize=15)
    a2.axhline(0.5, color="black", ls="--", lw=1.5)
    a2.set_ylim(0, 1)
    a2.set_ylabel("accuracy of the best random guesser")
    a2.set_title("Peeking makes pure luck look like skill")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-validation-and-peeking.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
