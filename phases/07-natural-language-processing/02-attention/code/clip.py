# 레슨 07/02 클립: 질의가 고리를 따라 돌면 어텐션 가중치 막대가 뜻이 가까운 낱말로 옮겨 가는 모습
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

FPS, N = 12, 72
BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "#999999"
fig, (ax, bx) = plt.subplots(1, 2, figsize=(4.8, 3.2), dpi=100, gridspec_kw={"width_ratios": [1, 1.1]})
fig.subplots_adjust(0.02, 0.12, 0.98, 0.8, wspace=0.12)


def draw(f):
    deg = 360 * min(f, N - 1) / N
    q = m.query(deg)
    _, w = m.attention(q[None], m.K, m.K, scale=3.0)
    w = w[0]
    ax.clear()
    ax.set_xlim(-2.2, 1.9)
    ax.set_ylim(-1.5, 1.5)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.add_patch(plt.Circle((0, 0), 1, fill=False, ec=GREY, lw=1))
    for i, n in enumerate(m.WORDS):
        x, y = m.K[i]
        ax.plot([0, x], [0, y], color=ORANGE, lw=0.5 + 7 * w[i], alpha=0.8)
        ax.scatter(x, y, s=60, color=BLUE, zorder=3)
        ax.text(1.3 * x, 1.25 * y, n, ha="center", va="center", fontsize=9)
    ax.annotate("", xy=q * 0.75, xytext=(0, 0), arrowprops=dict(arrowstyle="->", color="black", lw=2))
    ax.set_title("query", fontsize=10)
    bx.clear()
    bx.barh(range(len(m.WORDS)), w, color=ORANGE)
    bx.set_yticks(range(len(m.WORDS)), m.WORDS, fontsize=9)
    bx.invert_yaxis()
    bx.set_xlim(0, 1)
    bx.set_title("weights", fontsize=10)
    bx.tick_params(axis="x", labelsize=8)
    top = int(np.argmax(w))
    fig.suptitle(f"top word: {m.WORDS[top]} ({w[top]:.2f})   sum = {w.sum():.1f}", fontsize=11, y=0.99)
    return []


anim = FuncAnimation(fig, draw, frames=N + 12, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
