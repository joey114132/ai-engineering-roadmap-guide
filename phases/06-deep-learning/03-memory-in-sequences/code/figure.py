# 레슨 06/03 그림: forget gate 값에 따라 24 단계 뒤에 신호가 얼마나 남는지를 단순 RNN 과 견주어 그린다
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


def main():
    f = np.linspace(0.5, 0.995, 60)
    kept = [m.remembered(m.lstm_run, 24, bf=m.logit(v)) for v in f]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(f, kept, color="#0072B2", lw=2.4, label="gated cell")
    ax.axhline(max(m.remembered(m.rnn_run, 24), 1e-6), color="#D55E00", lw=2.2, label="plain RNN (about zero)")
    ax.set_xlabel("forget gate value (share of old memory kept per step)")
    ax.set_ylabel("signal left after 24 steps")
    ax.set_title("The closer the forget gate is to 1, the longer the memory")
    ax.legend()
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-forget-gate.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
