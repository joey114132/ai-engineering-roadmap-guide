# 레슨 06/03 클립: 신호가 도착한 뒤 단계가 지날수록 RNN 은 잃고 게이트 셀과 attention 은 간직하는 모습
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FFMpegWriter, FuncAnimation, PillowWriter

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

FPS, T, HOLD = 12, 24, 20
ts = np.arange(1, T + 1)
SERIES = {
    "plain RNN": ("#D55E00", [m.remembered(m.rnn_run, t) for t in ts]),
    "gated cell": ("#0072B2", [m.remembered(m.lstm_run, t) for t in ts]),
    "attention weight on the pulse": ("#009E73", [float(m.attend_weights(t)[0]) for t in ts]),
}
fig, ax = plt.subplots(figsize=(4.8, 3.6), dpi=100)
fig.subplots_adjust(0.17, 0.3, 0.97, 0.9)
ax.set_xlim(1, T + 9)
ax.set_ylim(0, 1.05)
ax.set_xlabel("steps since the pulse arrived", fontsize=10)
ax.set_ylabel("how much is left", fontsize=10)
ax.set_title("A pulse arrives at step 1", fontsize=12)
lines = {k: ax.plot([], [], color=c, lw=3, label=k)[0] for k, (c, _) in SERIES.items()}
dots = {k: ax.plot([], [], "o", color=c, ms=8)[0] for k, (c, _) in SERIES.items()}
SHORT = {"plain RNN": "RNN", "gated cell": "gated", "attention weight on the pulse": "attention"}
tags = {k: ax.text(T + 1, 0, SHORT[k], color=c, fontsize=10, va="center") for k, (c, _) in SERIES.items()}
txt = fig.text(0.5, 0.03, "", ha="center", fontsize=11)


def draw(f):
    k = min(f, T - 1)
    for name, (c, ys) in SERIES.items():
        lines[name].set_data(ts[:k + 1], ys[:k + 1])
        dots[name].set_data([ts[k]], [ys[k]])
        tags[name].set_position((ts[k] + 0.8, ys[k] + (0.06 if name == 'plain RNN' else 0)))
    txt.set_text(f"step {ts[k]}:  RNN {SERIES['plain RNN'][1][k]:.3f}  gated {SERIES['gated cell'][1][k]:.2f}  attention {SERIES['attention weight on the pulse'][1][k]:.2f}")
    return []


anim = FuncAnimation(fig, draw, frames=T + HOLD, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
