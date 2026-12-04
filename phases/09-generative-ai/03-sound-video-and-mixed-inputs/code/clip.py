# 레슨 09/03 클립: 파형 위에서 창이 미끄러지며 스펙트로그램 열이 하나씩 쌓이는 모습(440 Hz 에서 1500 Hz 로 음이 바뀜)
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

FPS, HOLD = 12, 12
BLUE, ORANGE = "#0072B2", "#D55E00"
wave = np.concatenate([m.tone([440.0], 0.5), m.tone([1500.0], 0.5)])
spec = m.spectrogram(wave)
n_cols = spec.shape[0]
STEP = 2  # columns revealed per frame
FRAMES = n_cols // STEP + 1
t = np.arange(len(wave)) / m.RATE
view = slice(0, 400)  # only show a short stretch of the wave at a time, so the shape is visible

fig = plt.figure(figsize=(4.8, 4.8), dpi=100)
ax_w = fig.add_axes([0.18, 0.58, 0.76, 0.2])
ax_s = fig.add_axes([0.18, 0.12, 0.76, 0.36])
head = fig.text(0.5, 0.93, "", ha="center", fontsize=16)
sub = fig.text(0.5, 0.85, "", ha="center", fontsize=12.5, color="#555555")


def draw(frame):
    k = min(frame * STEP, n_cols - 1)
    start = k * m.HOP
    seg = slice(max(0, start - 100), start + 300)
    ax_w.clear()
    ax_w.plot(t[seg], wave[seg], color=BLUE, lw=1.2)
    ax_w.axvspan(t[start], t[start + m.WIN - 1], color=ORANGE, alpha=0.3)
    ax_w.set_yticks([])
    ax_w.set_xlabel("time (s)", fontsize=9)
    shown = np.zeros_like(spec)
    shown[:k + 1] = spec[:k + 1]
    ax_s.clear()
    ax_s.imshow(shown.T, origin="lower", aspect="auto", cmap="viridis", extent=[0, 1.0, 0, m.RATE / 2], vmin=0, vmax=spec.max())
    ax_s.set_ylim(0, 2000)
    ax_s.set_xlabel("time (s)", fontsize=9)
    ax_s.set_ylabel("Hz", fontsize=10)
    peak = bin_peak = spec[k].argmax()
    head.set_text("sound as a picture")
    sub.set_text(f"slice {k + 1} of {n_cols}, loudest pitch {m.bin_hz(int(peak)):.0f} Hz")
    return []


anim = FuncAnimation(fig, draw, frames=FRAMES + HOLD, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
