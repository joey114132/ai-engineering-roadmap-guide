# 레슨 08/03 그림: LoRA 랭크별 손실 곡선과, 비트 수에 따른 양자화 오차(이상치 있을 때와 블록으로 고쳤을 때)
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
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 5))
    W0, W1 = m.make_task()
    for r, c in ((1, ORANGE), (2, BLUE)):
        a1.semilogy(m.lora_fit(W0, W1, r)[2], color=c, lw=2.5, label=f"rank {r}")
    a1.set_xlabel("training step")
    a1.set_ylabel("loss (log scale)")
    a1.set_title("Rank 2 matches a rank 2 change")
    a1.legend()
    w, bits = m.with_outlier(), [8, 7, 6, 5, 4, 3]
    a2.semilogy(bits, [m.quant_error(w, b) for b in bits], "o-", color=ORANGE, lw=2.5, label="one step for the tensor")
    a2.semilogy(bits, [m.quant_error(w, b, 64) for b in bits], "o-", color=BLUE, lw=2.5, label="a step per 64 weights")
    a2.semilogy(bits, [m.quant_error(w[1:], b) for b in bits], "--", color=GREY, lw=1.8, label="no outlier")
    a2.invert_xaxis()
    a2.set_xlabel("bits per weight")
    a2.set_ylabel("mean rounding error (log scale)")
    a2.set_title("An outlier costs bits, blocks win them back")
    a2.legend()
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-rank-and-outlier.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
