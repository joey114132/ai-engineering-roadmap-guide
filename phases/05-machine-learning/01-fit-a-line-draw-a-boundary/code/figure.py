# 레슨 05/01 그림: 맞춘 직선과 기준선, 그리고 판정 문턱을 바꿀 때 recall 과 accuracy 가 움직이는 모습
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "#555555"


def main():
    x, y = m.make_line_data()
    w, b, loss = m.fit_line_gd(x, y)[-1]
    X, t = m.make_blobs()
    w2, b2, _, _ = m.fit_logistic_gd(X, t)[-1]
    ths = np.linspace(0.1, 0.9, 17)
    rec = [m.recall(t, m.predict_class(w2, b2, X, th)) for th in ths]
    acc = [m.accuracy(t, m.predict_class(w2, b2, X, th)) for th in ths]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5.4))
    ax1.scatter(x, y, color=GREY, s=45)
    xs = np.array([0, 1])
    ax1.plot(xs, w * xs + b, color=BLUE, lw=3, label=f"fitted line, error {loss:.2f}")
    ax1.axhline(y.mean(), color=ORANGE, ls="--", lw=2, label=f"always the mean, error {m.baseline_mse(y):.2f}")
    ax1.set_xlabel("scaled study time")
    ax1.set_ylabel("score")
    ax1.set_title("The line cuts the error by a factor of %.0f" % (m.baseline_mse(y) / loss))
    ax1.legend(loc="upper left", fontsize=11)
    ax2.plot(ths, rec, color=BLUE, lw=3, label="recall")
    ax2.plot(ths, acc, color=ORANGE, lw=3, label="accuracy")
    ax2.set_xlabel("probability needed to say class 1 (threshold)")
    ax2.set_ylabel("fraction of rows")
    ax2.set_ylim(0.5, 1.02)
    ax2.set_title("A lower threshold finds more class 1 rows")
    ax2.legend(loc="lower left", fontsize=12)
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-line-and-threshold.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
