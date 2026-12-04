# 레슨 13/01 클립: 한 질의에서 probe 하는 목록이 1, 2, 3개로 늘 때 훑는 점과 찾아낸 이웃이 어떻게 달라지는지 보여 준다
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

FPS, PER, HOLD, RAMP = 12, 24, 10, 8
P = m.make_data(m.N)
idx = m.build(P, m.LISTS)
centres, lists = idx
# a query that one probe gets wrong but three probes get right
Q = next(q for q in m.make_queries() if m.recall(m.search(idx, P, q, m.K, 1)[0], m.brute(P, q, m.K)) <= 0.6
         and m.recall(m.search(idx, P, q, m.K, 3)[0], m.brute(P, q, m.K)) == 1.0)
truth = m.brute(P, Q, m.K)
stages = [m.search(idx, P, Q, m.K, n) for n in (1, 2, 3)]  # (ids, distance checks, probed lists)
owner = np.zeros(len(P), int)
for j, l in enumerate(lists):
    owner[l] = j
pal = plt.get_cmap("tab20")(np.arange(m.LISTS))
xy = np.array(P)

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.02, 0.02, 0.98, 0.84)
ax.set_xlim(-4.6, 4.6)
ax.set_ylim(-4.6, 4.6)
ax.set_aspect("equal")
ax.axis("off")
dots = ax.scatter(xy[:, 0], xy[:, 1], s=14, c=pal[owner], zorder=2)
ax.scatter(*np.array(centres).T, marker="x", color="black", s=40, zorder=3)
ax.scatter(xy[truth, 0], xy[truth, 1], s=120, facecolors="none", edgecolors="black", linewidths=1.6, zorder=4)
ax.scatter(*Q, marker="*", s=260, color="#D55E00", zorder=5)
found = ax.scatter([], [], s=34, color="#D55E00", zorder=6)
title = fig.text(0.5, 0.93, "", ha="center", fontsize=14)
sub = fig.text(0.5, 0.875, "", ha="center", fontsize=12, color="#009E73")


def draw(frame):
    s = min(frame // PER, 2)
    t = frame - s * PER
    ids, ops, probed = stages[s]
    prev = stages[s - 1][2] if s else []
    alpha = np.full(len(P), 0.1)
    for j in probed:
        alpha[owner == j] = 1.0 if j in prev else 0.1 + 0.9 * min(t / RAMP, 1)
    colors = pal[owner].copy()
    colors[:, 3] = alpha
    dots.set_facecolors(colors)
    shown = ids if t >= RAMP else (stages[s - 1][0] if s else [])
    found.set_offsets(xy[shown] if len(shown) else np.empty((0, 2)))
    n_found = len(set(shown) & set(truth))
    checks = ops if t >= RAMP else (stages[s - 1][1] if s else m.LISTS)
    title.set_text(f"lists probed: {s + 1}   checks: {checks} (brute force: {m.N})")
    sub.set_text(f"found {n_found} of {m.K} true neighbours")
    return []


anim = FuncAnimation(fig, draw, frames=3 * PER + HOLD, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
