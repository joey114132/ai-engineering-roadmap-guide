# 레슨 01/03 클립: 메일이 하나씩 도착하며 걸러진 메일 중 스팸 비율의 추정이 정확한 값 쪽으로 가라앉는 것을 보여 준다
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

FPS, HOLD, FRAMES, N = 12, 8, 56, 20_000
BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "#555555"
TRACE = np.array(m.simulate(N, 0.02, 0.99, 0.05, seed=3))
EXACT = m.bayes(0.02, 0.99, 0.05)
SEEN = np.unique(np.geomspace(100, N, FRAMES).astype(int))  # how many emails have arrived at each frame

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.14, 0.24, 0.80, 0.88)
ax.set_xscale("log")
ax.set_xlim(100, N)
ax.set_ylim(0, 0.8)
ax.set_xlabel("emails seen")
ax.set_ylabel("spam share of flagged")
ax.axhline(EXACT, color=GREY, ls="--", lw=1.6)
rax = ax.twinx()  # the exact value is labelled in the right margin so the trace never crosses it
rax.set_ylim(ax.get_ylim())
rax.set_yticks([EXACT])
rax.set_yticklabels([f"exact\n{EXACT:.3f}"], color=GREY, fontsize=12)
rax.tick_params(length=0, pad=4)
line, = ax.plot([], [], color=BLUE, lw=2.2)
dot, = ax.plot([], [], "o", color=ORANGE, ms=8, clip_on=False)
fig.text(0.5, 0.94, "count the flagged mail as it arrives", ha="center", fontsize=14)
txt = fig.text(0.5, 0.08, "", ha="center", fontsize=14, color=BLUE)


def draw(frame):
    k = SEEN[min(max(frame - HOLD, 0), len(SEEN) - 1)]
    xs = np.arange(100, k + 1)
    line.set_data(xs, TRACE[99:k])
    dot.set_data([k], [TRACE[k - 1]])
    txt.set_text(f"after {k} emails the estimate is {TRACE[k - 1]:.3f}")
    return []


anim = FuncAnimation(fig, draw, frames=HOLD + len(SEEN) + 10, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
