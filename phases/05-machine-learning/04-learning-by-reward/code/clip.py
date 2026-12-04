# 레슨 05/04 클립: 에피소드가 쌓일수록 걸음 수가 최단 거리로 줄고 Q 값이 목표에서부터 번져 나간다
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

H = m.train()[:30]
STEPS = [h[1] for h in H]
BLUE, ORANGE = "#0072B2", "#D55E00"
FPS, HOLD = 6, 8

fig, (a1, a2) = plt.subplots(2, 1, figsize=(4.8, 5.4), dpi=100)
fig.subplots_adjust(0.16, 0.12, 0.96, 0.92, hspace=0.5)
(line,) = a1.plot([], [], color=BLUE, lw=2.5, marker="o", ms=5)
a1.axhline(m.GOAL, color="black", ls=":", lw=1.5)
a1.set_xlim(0, 30)
a1.set_ylim(0, max(STEPS) + 4)
a1.set_xlabel("episode", fontsize=11)
a1.set_ylabel("steps", fontsize=11)
t1 = a1.set_title("", fontsize=13)
bars = a2.bar(range(m.GOAL), np.zeros(m.GOAL), color=BLUE, width=0.6)
a2.set_ylim(0, 1.1)
a2.set_xticks(range(m.GOAL))
a2.set_xlabel("cell (goal is cell 5)", fontsize=11)
a2.set_ylabel("Q of moving right", fontsize=11)
a2.set_title("learned value of each cell", fontsize=13)


def draw(frame):
    i = min(frame, len(H) - 1)
    line.set_data(range(1, i + 2), STEPS[: i + 1])
    t1.set_text(f"episode {i + 1}: {STEPS[i]} steps (shortest {m.GOAL})")
    for b, v in zip(bars, H[i][0][: m.GOAL, 1]):
        b.set_height(v)
    return []


anim = FuncAnimation(fig, draw, frames=len(H) + HOLD, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
