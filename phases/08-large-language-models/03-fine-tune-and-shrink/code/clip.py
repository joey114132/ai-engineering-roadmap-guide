# 레슨 08/03 클립: 같은 가중치 곡선이 8비트에서 2비트로 갈수록 거친 계단이 되고 오차와 메모리가 숫자로 바뀐다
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

FPS, PER = 12, 12
BITS = [8, 6, 5, 4, 3, 2]
BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "#999999"
w = np.sort(np.random.default_rng(3).normal(0, 1, 64))
x = np.arange(w.size)

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.14, 0.12, 0.95, 0.72)
head = fig.text(0.5, 0.92, "", ha="center", fontsize=15)
sub = fig.text(0.5, 0.82, "", ha="center", fontsize=12.5, color="#555555")


def draw(frame):
    bits = BITS[min(frame // PER, len(BITS) - 1)]
    q = m.quantize(w, bits)
    ax.clear()
    ax.plot(x, w, "o", color=GREY, ms=4, label="original weights")
    ax.step(x, q, where="mid", color=BLUE, lw=2.6, label="after rounding")
    ax.set_ylim(-3.3, 3.3)
    ax.set_xlabel("weights, sorted", fontsize=12)
    ax.set_ylabel("value", fontsize=12)
    ax.legend(loc="upper left", fontsize=10)
    head.set_text(f"{bits} bits: {2 ** bits - 1} possible values")
    sub.set_text(f"mean error {m.quant_error(w, bits):.3f}, 7 billion weights take {m.model_gb(7e9, bits):.1f} GB")
    return []


anim = FuncAnimation(fig, draw, frames=PER * len(BITS), interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
