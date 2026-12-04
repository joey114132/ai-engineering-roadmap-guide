# 레슨 01/01 클립: 격자 위의 점들이 행렬 A 로 옮겨지고, 고유벡터 화살표만 자기 직선 위에서 늘어난다
import importlib.util
import math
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

A = m.A
FPS, HOLD, MOVE = 12, 12, 48  # 1 s at the start, 4 s of motion, 1 s at the end: 6 s in all
BLUE, GREEN, GREY = "#0072B2", "#009E73", "#999999"
(lam, ev), _ = m.eig2(A)
GENERIC = [1.5, 0.0]               # an arrow that is not an eigenvector
EIGEN = [1.5 * c for c in ev]      # an arrow along the pull
KS = np.arange(-1.5, 1.6, 0.5)  # the sheet is a square, 3 wide, with a line every half unit
LINES = [[[k, s] for s in np.linspace(-1.5, 1.5, 21)] for k in KS] + [[[s, k] for s in np.linspace(-1.5, 1.5, 21)] for k in KS]


def move(M, pts):
    return np.array([m.matvec(M, list(p)) for p in pts])


def t_at(frame):
    u = min(max((frame - HOLD) / MOVE, 0.0), 1.0)
    return u * u * (3 - 2 * u)  # smoothstep: starts and stops gently


fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.02, 0.2, 0.98, 0.88)
ax.set_xlim(-3.6, 3.6)
ax.set_ylim(-3.6, 3.6)
ax.set_aspect("equal")
ax.axis("off")
for ln in LINES:
    ax.plot(*np.array(ln).T, color="#e3e3e3", lw=1.2)           # the sheet before it moves
grid = [ax.plot([], [], color=GREY, lw=1.4)[0] for _ in LINES]
ax.plot(*(np.array([ev, [-c for c in ev]]) * 3.6).T, "--", color=GREEN, lw=1.3, alpha=0.7)  # the eigenvector's line
for v, c in ((GENERIC, "#c8d9e8"), (EIGEN, "#bfe6da")):
    ax.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=c, lw=3))   # ghost of the start
gen = ax.annotate("", xy=GENERIC, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=3.4))
eig = ax.annotate("", xy=EIGEN, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=3.4))
fig.text(0.5, 0.94, f"A = {A}", ha="center", fontsize=15)
txt_e = fig.text(0.5, 0.12, "", ha="center", fontsize=15, color=GREEN)
txt_g = fig.text(0.5, 0.05, "", ha="center", fontsize=15, color=BLUE)


def draw(frame):
    M = m.blend(A, t_at(frame))
    for art, ln in zip(grid, LINES):
        art.set_data(*move(M, ln).T)
    g, e = m.matvec(M, GENERIC), m.matvec(M, EIGEN)
    gen.xy, eig.xy = tuple(g), tuple(e)
    stay = abs(e[0] * ev[1] - e[1] * ev[0])  # distance of the tip from the green line
    txt_e.set_text(f"green: length x{math.hypot(*e) / math.hypot(*EIGEN):.2f}, off its line by {stay:.2f}")
    txt_g.set_text(f"blue: turned {math.degrees(math.atan2(g[1], g[0])):.1f} degrees")
    return []


anim = FuncAnimation(fig, draw, frames=2 * HOLD + MOVE, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
