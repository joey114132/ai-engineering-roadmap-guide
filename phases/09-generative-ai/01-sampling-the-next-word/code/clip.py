# 레슨 09/01 클립: p 를 올리면 확률 막대가 큰 것부터 하나씩 남고 꼬리가 회색으로 잘려 나간다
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

FPS, MOVE, HOLD = 12, 60, 12
BLUE, GREY, ORANGE = "#0072B2", "#cccccc", "#D55E00"
P = np.array(m.softmax(m.LOGITS))
CUM = np.cumsum(P)

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.17, 0.2, 0.95, 0.74)
head = fig.text(0.5, 0.92, "", ha="center", fontsize=16)
sub = fig.text(0.5, 0.84, "", ha="center", fontsize=12.5, color="#555555")


def draw(frame):
    p = 0.05 + 0.95 * min(frame / MOVE, 1.0)
    kept = np.array(m.top_p(list(P), p)) > 0
    ax.clear()
    ax.bar(range(len(P)), P, color=[BLUE if k else GREY for k in kept])
    ax.plot(range(len(P)), CUM, "o-", color=ORANGE, lw=2, ms=4)
    ax.axhline(p, color=ORANGE, ls="--", lw=1.4)
    ax.set_xticks(range(len(P)), m.WORDS, rotation=45, ha="right", fontsize=11)
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("probability / running total", fontsize=11)
    head.set_text(f"top-p = {p:.2f}")
    sub.set_text(f"keeps {kept.sum()} of {len(P)} words, kept mass {P[kept].sum():.2f}")
    return []


anim = FuncAnimation(fig, draw, frames=MOVE + HOLD, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
