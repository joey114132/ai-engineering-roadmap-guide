# 레슨 06/04 클립: 계산 그래프를 따라 값이 앞으로 흐르고 기울기가 거꾸로 흘러 w, x, b 에 도착하는 모습
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FFMpegWriter, FuncAnimation, PillowWriter

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

FPS, PER, HOLD = 12, 4, 14
w, x, b = m.Value(0.8), m.Value(2.0), m.Value(-1.0)
wx = w * x
z = wx + b
out = z.tanh()
out.backward()
ORDER = m.graph(out)
NAME = {id(w): "w", id(x): "x", id(b): "b", id(wx): "w*x", id(z): "+ b", id(out): "tanh"}
POS = {id(x): (0.5, 2.4), id(w): (0.5, 0.5), id(wx): (2.2, 1.5), id(b): (2.2, 0.0), id(z): (3.9, 0.9), id(out): (5.4, 0.9)}
EDGES = [(id(p), id(v)) for v in ORDER for p in v._parents]
N = len(ORDER)
BLUE, ORANGE = "#0072B2", "#D55E00"

fig, ax = plt.subplots(figsize=(4.8, 3.0), dpi=100)
fig.subplots_adjust(0, 0.14, 1, 0.9)
ax.set_xlim(-0.4, 6.2)
ax.set_ylim(-1.1, 2.9)
ax.axis("off")
for a, c in EDGES:
    ax.annotate("", xy=POS[c], xytext=POS[a], arrowprops=dict(arrowstyle="-|>", color="#cccccc", lw=2, shrinkA=16, shrinkB=16))
circles = {id(v): ax.scatter(*POS[id(v)], s=1500, c="white", edgecolors="#999999", linewidths=2.5, zorder=3) for v in ORDER}
labels = {id(v): ax.text(*POS[id(v)], NAME[id(v)], ha="center", va="center", fontsize=11, zorder=4) for v in ORDER}
notes = {id(v): ax.text(POS[id(v)][0], POS[id(v)][1] - 0.48, "", ha="center", va="top", fontsize=10) for v in ORDER}
title = fig.text(0.5, 0.93, "", ha="center", fontsize=13)
foot = fig.text(0.5, 0.04, "", ha="center", fontsize=11, color="#555555")


def draw(f):
    k = f // PER
    fwd = min(k, N)
    bwd = min(max(k - N, 0), N)
    title.set_text("forward: compute and record" if k < N else "backward: pass the gradient back")
    for i, v in enumerate(ORDER):
        c, n = circles[id(v)], notes[id(v)]
        if i < fwd:
            c.set_edgecolor(BLUE)
            n.set_text(f"{v.data:.3f}")
            n.set_color(BLUE)
        else:
            c.set_edgecolor("#999999")
            n.set_text("")
        j = N - 1 - i  # the output is handled first on the way back
        if j < bwd:
            c.set_edgecolor(ORANGE)
            n.set_text(f"{v.data:.3f}\ngrad {v.grad:.3f}")
            n.set_color(ORANGE)
    foot.set_text(f"d out / d w = {w.grad:.3f}" if bwd == N else "")
    return []


anim = FuncAnimation(fig, draw, frames=2 * N * PER + HOLD, interval=1000 / FPS, blit=False)
out_dir = HERE.parent / "assets"
out_dir.mkdir(exist_ok=True)
anim.save(out_dir / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out_dir / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out_dir / "clip.gif", (out_dir / "clip.gif").stat().st_size)
