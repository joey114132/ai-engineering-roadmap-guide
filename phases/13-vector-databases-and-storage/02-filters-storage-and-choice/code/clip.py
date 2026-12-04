# 레슨 13/02 클립: 필터가 점의 100%에서 2%만 남기도록 조여질 때 사후 필터의 결과는 사라지고 사전 필터는 5개를 지킨다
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

FPS, SWEEP, HOLD, K = 12, 60, 14, 5
P, T, QS = m.make_world()
Q = QS[0]
xy, tags = np.array(P), np.array(T)
top = m.nearest(P, Q, K)  # the 5 nearest of all points

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.02, 0.02, 0.98, 0.82)
ax.set_xlim(-4.3, 4.3)
ax.set_ylim(-4.3, 4.3)
ax.set_aspect("equal")
ax.axis("off")
dots = ax.scatter(xy[:, 0], xy[:, 1], s=16, color="#bbbbbb", zorder=2)
ax.scatter(*Q, marker="*", s=300, color="black", zorder=6)
ring = ax.scatter(xy[top, 0], xy[top, 1], s=150, facecolors="none", edgecolors="#D55E00", linewidths=2, zorder=4)
post = ax.scatter([], [], s=70, color="#D55E00", zorder=5)
pre = ax.scatter([], [], s=90, marker="s", facecolors="none", edgecolors="#0072B2", linewidths=2.2, zorder=5)
head = fig.text(0.5, 0.92, "", ha="center", fontsize=14)
l1 = fig.text(0.5, 0.865, "", ha="center", fontsize=12.5, color="#D55E00")
l2 = fig.text(0.5, 0.82, "", ha="center", fontsize=12.5, color="#0072B2")


def draw(frame):
    s = 0.02 ** (min(frame, SWEEP) / SWEEP)  # keep share falls from 100% to 2%
    keep = tags < s
    c = np.where(keep[:, None], np.array([[0.25, 0.25, 0.25, 1.0]]), np.array([[0.8, 0.8, 0.8, 0.5]]))
    dots.set_facecolors(c)
    a, b = m.post_filter(P, T, Q, K, s), m.pre_filter(P, T, Q, K, s)
    post.set_offsets(xy[a] if a else np.empty((0, 2)))
    pre.set_offsets(xy[b] if b else np.empty((0, 2)))
    head.set_text(f"filter keeps {s:.0%} of the points")
    l1.set_text(f"filter after search: {len(a)} of {K} results")
    l2.set_text(f"filter before search: {len(b)} of {K} results")
    return []


anim = FuncAnimation(fig, draw, frames=SWEEP + HOLD, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
