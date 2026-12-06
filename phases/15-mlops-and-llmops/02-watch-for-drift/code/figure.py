# 레슨 15/02 그림: 창마다 PSI 막대와 경보 선, 그리고 기준 분포 대비 창 분포의 변화를 한 장에 그린다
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
    ref, windows = m.make_stream()
    rows = m.watch(ref, windows)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5.4))
    ax1.bar([r["window"] for r in rows], [r["psi"] for r in rows], color=[ORANGE if r["alert"] else BLUE for r in rows])
    ax1.axhline(m.THRESHOLD, color=GREY, ls="--", lw=1.6)
    ax1.text(0, m.THRESHOLD + 0.1, f"alert threshold {m.THRESHOLD}", color=GREY, fontsize=12)
    ax1.set_xlabel("live window (time order)")
    ax1.set_ylabel("PSI against training data")
    ax1.set_title("PSI jumps once the inputs move")
    bins = [-4 + 0.25 * i for i in range(41)]
    ax2.hist(ref, bins=bins, density=True, histtype="step", color=GREY, lw=2, label="training data")
    for w, c in ((0, BLUE), (len(windows) - 1, ORANGE)):
        ax2.hist(windows[w], bins=bins, density=True, alpha=0.5, color=c, label=f"window {w}")
    ax2.set_xlabel("feature value")
    ax2.set_ylabel("density of requests")
    ax2.set_title("The last window sits far right")
    ax2.legend(frameon=False, fontsize=11)
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-psi-by-window.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
