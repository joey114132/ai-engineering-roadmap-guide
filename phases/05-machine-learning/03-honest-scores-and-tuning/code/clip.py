# 레슨 05/03 클립: 다항식 차수를 1 에서 9 로 올리면 곡선이 훈련 점에 붙고 검증 오차는 바닥을 찍고 치솟는다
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

x, y = m.make_data()
(xd, yd), _ = m.split(x, y)
TR, CV = m.sweep(xd, yd)
BEST = m.pick(xd, yd)
gx = np.linspace(-1, 1, 200)
BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "#999999"
FPS, STEP = 8, 8

fig, (a1, a2) = plt.subplots(2, 1, figsize=(4.8, 5.4), dpi=100)
fig.subplots_adjust(0.14, 0.05, 0.96, 0.92, hspace=0.35)
a1.scatter(xd, yd, color=GREY, s=26)
a1.set_xlim(-1, 1)
a1.set_ylim(-2, 2)
a1.set_xticks([])
a1.set_yticks([])
(curve,) = a1.plot([], [], color=BLUE, lw=3)
t1 = a1.set_title("", fontsize=13)
a2.semilogy(m.DEGREES, TR, color=BLUE, lw=2.5)
a2.semilogy(m.DEGREES, CV, color=ORANGE, lw=2.5)
dot_t, = a2.plot([], [], "o", color=BLUE, ms=11)
dot_c, = a2.plot([], [], "o", color=ORANGE, ms=11)
a2.set_xlim(0.5, 9.5)
a2.set_xticks([])
a2.set_yticks([])
a2.set_xlabel("degree 1 to 9", fontsize=11)
a2.text(1.2, CV[8] * 0.15, "blue: training", color=BLUE, fontsize=11)
a2.text(1.2, CV[8] * 0.45, "orange: validation", color=ORANGE, fontsize=11)


def draw(frame):
    d = min(frame // STEP + 1, 9)
    c = m.fit(xd, yd, d)
    curve.set_data(gx, np.clip(np.vander(gx, d + 1) @ c, -2, 2))
    dot_t.set_data([d], [TR[d - 1]])
    dot_c.set_data([d], [CV[d - 1]])
    tag = "  <- best" if d == BEST else ""
    t1.set_text(f"degree {d}: validation error {CV[d - 1]:.2f}{tag}")
    return []


anim = FuncAnimation(fig, draw, frames=STEP * 9 + 6, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
