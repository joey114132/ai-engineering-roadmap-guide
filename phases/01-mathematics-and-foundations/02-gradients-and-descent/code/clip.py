# 레슨 01/02 클립: 같은 골짜기를 세 가지 학습률로 내려가며 느린 것, 알맞은 것, 튀어 나가는 것을 보여 준다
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

FPS, HOLD, N = 12, 8, 30
RUNS = [(0.02, "#555555"), (0.1, "#009E73"), (0.3, "#D55E00")]
PATHS = [m.descend([-2.0, 1.5], lr, N) for lr, _ in RUNS]

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.1, 0.22, 0.96, 0.9)
gx, gy = np.meshgrid(np.linspace(-3, 4, 120), np.linspace(-3, 3, 120))
ax.contour(gx, gy, (gx - 1) ** 2 + 4 * (gy + 0.5) ** 2, levels=[0.5, 2, 5, 10, 20, 35], colors="#cccccc", linewidths=1)
ax.set_xlim(-3, 4)
ax.set_ylim(-3, 3)
ax.set_aspect("equal")
ax.set_xticks([])
ax.set_yticks([])
ax.plot(1, -0.5, "*", color="black", ms=12)
trails = [ax.plot([], [], "-", color=c, lw=2)[0] for _, c in RUNS]
dots = [ax.plot([], [], "o", color=c, ms=9)[0] for _, c in RUNS]
fig.text(0.5, 0.94, "same valley, three step sizes", ha="center", fontsize=14)
labels = [fig.text(0.5, 0.15 - 0.055 * i, "", ha="center", fontsize=13, color=c) for i, (_, c) in enumerate(RUNS)]


def draw(frame):
    k = min(max(frame - HOLD, 0), N)
    for i, ((lr, _), path) in enumerate(zip(RUNS, PATHS)):
        xs, ys = zip(*path[: k + 1])
        trails[i].set_data(xs, ys)
        dots[i].set_data([xs[-1]], [ys[-1]])
        labels[i].set_text(f"lr {lr}: loss {m.f(path[k]):.3g}")
    return []


anim = FuncAnimation(fig, draw, frames=HOLD + N + 10, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
