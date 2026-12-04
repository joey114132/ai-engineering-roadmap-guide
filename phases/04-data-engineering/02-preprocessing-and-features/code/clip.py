# 레슨 04/02 클립: 빈 나이가 학습 중앙값으로 채워지고 모든 점이 학습 평균과 퍼짐으로 스케일된다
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

tr, te = m.split(len(m.AGE))
P = m.fit_numeric(m.AGE[tr])
Z = m.apply_numeric(P, m.AGE)
honest, _ = m.leak_gap(m.AGE, tr, te)
is_test = np.isin(np.arange(len(m.AGE)), te)
GAP = np.isnan(m.AGE)
GAP_X = 0.3 + 0.6 * (np.cumsum(GAP) - 1)  # missing ages start side by side (0.3, 0.9) so each marker is visible
FILLED = np.where(GAP, P["median"], m.AGE)
raw_x = lambda a: 1.2 + (a - 20) / 45 * 7.6  # noqa: E731  ages 20..65 on the top line
sc_x = lambda z: 5 + z * 1.6  # noqa: E731  scaled values on the bottom line
FPS, H1, F1, H2, F2, H3 = 12, 8, 18, 6, 30, 16
BLUE, ORANGE, GREY, GREEN = "#0072B2", "#D55E00", "#999999", "#009E73"
ease = lambda u: u * u * (3 - 2 * u)  # noqa: E731

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.02, 0.02, 0.98, 0.98)
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis("off")
for y, name, ticks, f in ((7.2, "age (years)", (30, 40, 50, 60), raw_x), (2.6, "scaled age", (-2, -1, 0, 1, 2), sc_x)):
    ax.plot([0.8, 9.2], [y, y], color="#cccccc", lw=2)
    ax.text(0.8, y + 0.9, name, fontsize=13, color=GREY)
    for t in ticks:
        x = f(t)
        ax.plot([x, x], [y - 0.12, y + 0.12], color=GREY, lw=1.5)
        ax.text(x, y - 0.7, str(t), ha="center", fontsize=11, color=GREY)
ax.scatter([sc_x(0)], [2.6], marker="^", s=120, color=GREEN, zorder=5)
dots = ax.scatter([], [], s=130, zorder=4)
head = ax.text(5, 9.4, "", ha="center", fontsize=14, weight="bold")
foot = ax.text(5, 0.9, "", ha="center", fontsize=13)
ax.text(0.6, 6.4, "gap", fontsize=11, color=GREY, ha="center")
colors = np.where(is_test, ORANGE, BLUE)


def draw(frame):
    f1 = ease(np.clip((frame - H1) / F1, 0, 1))
    f2 = ease(np.clip((frame - H1 - F1 - H2) / F2, 0, 1))
    xr = np.where(GAP, GAP_X + f1 * (raw_x(P["median"]) - GAP_X), raw_x(FILLED))
    x = xr + f2 * (sc_x(Z) - xr)
    y = np.full(len(x), 7.2 + f2 * (2.6 - 7.2))
    dots.set_offsets(np.column_stack([x, y]))
    dots.set_color(colors)
    if f2 == 0:
        head.set_text("gaps filled: train median %g" % P["median"] if f1 >= 1 else "two ages have a gap")
        foot.set_text("blue = train, orange = test")
    else:
        head.set_text("scaled with train mean %.0f, spread %.1f" % (P["mean"], P["std"]))
        foot.set_text("test mean %.2f (train mean 0.00)" % honest if f2 == 1 else "")
    return []


n = H1 + F1 + H2 + F2 + H3
anim = FuncAnimation(fig, draw, frames=n, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
