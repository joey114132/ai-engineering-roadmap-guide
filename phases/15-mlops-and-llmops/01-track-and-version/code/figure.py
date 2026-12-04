# 레슨 15/01 그림: 학습률마다 손실 곡선과 최종 손실을 한 장에 그려 기록된 sweep 에서 최고 실행을 고른다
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
    hists = {lr: m.train(lr) for lr in m.LRS}
    best = min(hists, key=lambda lr: hists[lr][-1])
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5.4))
    for lr, h in hists.items():
        ax1.plot(h, color=ORANGE if lr == best else BLUE, lw=3 if lr == best else 1.4, alpha=1 if lr == best else 0.6)
        ax1.text(len(h) - 1, h[-1], f" lr {lr}", fontsize=11, color=GREY, va={0.3: "bottom", 0.5: "top"}.get(lr, "center"))
    ax1.set_yscale("log")
    ax1.set_xlim(0, 36)
    ax1.set_xlabel("training step")
    ax1.set_ylabel("loss (log scale)")
    ax1.set_title("One line of the log is one curve")
    ax2.bar([str(lr) for lr in hists], [h[-1] for h in hists.values()], color=[ORANGE if lr == best else BLUE for lr in hists])
    ax2.set_yscale("log")
    ax2.set_xlabel("learning rate")
    ax2.set_ylabel("final loss (log scale)")
    ax2.set_title(f"lr {best} wins, lr 1.2 blew up")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-sweep.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
