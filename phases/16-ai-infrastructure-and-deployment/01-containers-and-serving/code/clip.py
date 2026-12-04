# 레슨 16/01 클립: 같은 요청 흐름에서 한 건씩 처리하는 서버의 지연만 치솟고 batching 과 복제본 둘은 낮게 유지되는 모습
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

FPS, STEPS, HOLD = 12, 60, 12
ORANGE, BLUE, GREEN = "#D55E00", "#0072B2", "#009E73"
a = np.array(m.arrivals()) / 1000  # seconds
runs = [("one by one", dict(max_batch=1, max_wait=0), ORANGE), ("batch of 8", dict(max_batch=8, max_wait=10), BLUE),
        ("two replicas", dict(max_batch=1, max_wait=0, replicas=2), GREEN)]
lats = [np.array(m.simulate(list(a * 1000), **kw)[0]) for _, kw, _ in runs]

fig, ax = plt.subplots(figsize=(4.8, 4.4), dpi=100)
fig.subplots_adjust(0.17, 0.14, 0.96, 0.8)
ax.set_xlim(0, a[-1])
ax.set_ylim(0, 4800)
ax.set_xlabel("time (s)", fontsize=11)
ax.set_ylabel("latency of the newest request (ms)", fontsize=10)
ax.spines[["top", "right"]].set_visible(False)
lines = [ax.plot([], [], color=c, lw=2.2, label=n)[0] for n, _, c in runs]
ax.legend(frameon=False, fontsize=10, loc="upper left")
head = fig.text(0.5, 0.92, "60 requests per second arrive", ha="center", fontsize=13)
now = fig.text(0.5, 0.84, "", ha="center", fontsize=11)


def draw(frame):
    k = max(1, int(len(a) * min(frame + 1, STEPS) / STEPS))
    for ln, lat in zip(lines, lats):
        ln.set_data(a[:k], lat[:k])
    now.set_text("   ".join(f"{lat[k - 1]:.0f} ms" for lat in lats))
    return []


anim = FuncAnimation(fig, draw, frames=STEPS + HOLD, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
