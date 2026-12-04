# 레슨 16/02 클립: 데이터를 네 워커 몫으로 색칠해 두고 학습이 진행되면 워커 1 개와 4 개의 직선이 겹쳐서 같은 직선으로 가는 모습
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

FPS, HOLD = 12, 10
COLORS = ["#0072B2", "#D55E00", "#009E73", "#CC79A7"]
rows = m.make_data()
one, four = m.train(1, steps=30), m.train(4, steps=30)
xs = np.array([-1.1, 1.1])

fig, ax = plt.subplots(figsize=(4.8, 4.4), dpi=100)
fig.subplots_adjust(0.14, 0.14, 0.96, 0.78)
for p, c in zip(m.shard(rows, 4), COLORS):
    ax.scatter(*np.array(p).T, s=9, color=c, alpha=0.7)
ax.set_xlim(-1.1, 1.1)
ax.set_ylim(-2, 4.2)
ax.set_xlabel("x", fontsize=11)
ax.set_ylabel("y", fontsize=11)
ax.spines[["top", "right"]].set_visible(False)
(l1,) = ax.plot([], [], color="#222222", lw=5, alpha=0.35, label="1 worker")
(l4,) = ax.plot([], [], color="#222222", lw=1.8, label="4 workers")
ax.legend(frameon=False, fontsize=10, loc="lower right")
head = fig.text(0.5, 0.92, "each colour is one worker's shard", ha="center", fontsize=12)
info = fig.text(0.5, 0.84, "", ha="center", fontsize=11)


def draw(frame):
    k = min(frame, len(four["path"]) - 1)
    (w1, b1), (w4, b4) = one["path"][k], four["path"][k]
    l1.set_data(xs, w1 * xs + b1)
    l4.set_data(xs, w4 * xs + b4)
    info.set_text(f"step {k}: loss {four['loss'][k]:.3f}, lines differ by {abs(w1 - w4) + abs(b1 - b4):.0e}")
    return []


anim = FuncAnimation(fig, draw, frames=len(four["path"]) + HOLD, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
