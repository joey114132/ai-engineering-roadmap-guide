# 레슨 05/02 클립: k-means 중심이 무작위 시작점에서 세 구름의 한가운데로 이동하며 색이 바뀐다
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

X, TRUE = m.make_groups()
H = m.kmeans(X, 3, seed=3)[:7]
COL = ["#0072B2", "#D55E00", "#009E73"]
FPS, STEP = 10, 8

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.04, 0.04, 0.96, 0.9)
sc = ax.scatter(X[:, 0], X[:, 1], s=26, color="#999999")
cen = ax.scatter([], [], s=260, marker="*", edgecolor="black", lw=1.5, zorder=3)
ax.set_xlim(-6, 6)
ax.set_ylim(-5, 6)
ax.set_xticks([])
ax.set_yticks([])
title = ax.set_title("", fontsize=13)
trail = [ax.plot([], [], color=COL[j], lw=2, alpha=0.6)[0] for j in range(3)]


def draw(frame):
    r = min(frame // STEP, len(H) - 1)
    u = (frame % STEP + 1) / STEP if frame // STEP < len(H) - 1 else 1
    c, lab, inert = H[r]
    c2 = H[min(r + 1, len(H) - 1)][0]
    pos = c + (c2 - c) * min(u * 1.5, 1) if r < len(H) - 1 else c
    sc.set_color([COL[i] for i in lab])
    cen.set_offsets(pos)
    cen.set_color(COL)
    for j in range(3):
        path = np.array([h[0][j] for h in H[: r + 1]] + [pos[j]])
        trail[j].set_data(path[:, 0], path[:, 1])
    title.set_text(f"round {r + 1}: total distance {inert:.0f}")
    return []


anim = FuncAnimation(fig, draw, frames=STEP * len(H) + 6, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
