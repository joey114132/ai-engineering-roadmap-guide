# 레슨 03/01 클립: 이메일 여섯 점이 원래 단위에서 열 표준화로 옮겨 가며 납작한 띠가 둥글어지고 가장 가까운 이웃이 바뀌는 것을 보여 준다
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

FPS, HOLD, MOVE = 12, 12, 36
BLUE, ORANGE, GREEN = "#0072B2", "#D55E00", "#009E73"
Z = m.standardize(m.X)
fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.04, 0.2, 0.96, 0.88)
ax.set_aspect("equal")
ax.axis("off")
pts = ax.scatter(m.X[:, 0], m.X[:, 1], s=140, c=[ORANGE] + [BLUE] * 5, zorder=3)
line, = ax.plot([], [], color=GREEN, lw=3, zorder=2)
labels = [ax.text(0, 0, str(i), fontsize=12, ha="center", va="center", color="white", zorder=4) for i in range(6)]
fig.text(0.5, 0.94, "each column rescaled to mean 0, spread 1", ha="center", fontsize=13)
txt = fig.text(0.5, 0.1, "", ha="center", fontsize=14, color=GREEN)
sub = fig.text(0.5, 0.03, "", ha="center", fontsize=12, color="#555555")


def draw(frame):
    u = min(max((frame - HOLD) / MOVE, 0.0), 1.0)
    t = u * u * (3 - 2 * u)
    P = (1 - t) * (m.X - m.X.mean(axis=0)) / m.X.std(axis=0).max() + t * Z  # raw units shown centred, one scale for both columns
    P = P.copy()
    c = P.mean(axis=0)
    half = max(np.abs(P - c).max() * 1.2, 1e-9)
    ax.set_xlim(c[0] - half, c[0] + half)
    ax.set_ylim(c[1] - half, c[1] + half)
    pts.set_offsets(P)
    for i, lab in enumerate(labels):
        lab.set_position(P[i] + (0, 0.16 * half if i == 1 else 0))
        lab.set_color("black" if i == 1 and t < 0.3 else "white")
    j = m.nearest(P, 0)
    line.set_data([P[0, 0], P[j, 0]], [P[0, 1], P[j, 1]])
    txt.set_text(f"nearest to email 0: email {j}")
    sub.set_text("same scale on both axes" if t < 1 else "links now count as much as length")
    return []


anim = FuncAnimation(fig, draw, frames=HOLD + MOVE + 14, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
