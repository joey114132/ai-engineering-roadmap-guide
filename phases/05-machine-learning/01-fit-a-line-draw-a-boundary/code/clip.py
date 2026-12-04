# 레슨 05/01 클립: 경사 하강으로 직선이 점들에 맞춰지고 분류 경계가 두 점 구름 사이로 이동한다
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

x, y = m.make_line_data()
LH = m.fit_line_gd(x, y)
X, t = m.make_blobs()
CH = m.fit_logistic_gd(X, t)
BASE_MSE, BASE_ACC = m.baseline_mse(y), m.baseline_acc(t)
FPS, HOLD, MOVE, TAIL = 12, 6, 60, 14
BLUE, ORANGE, GREY, GREEN = "#0072B2", "#D55E00", "#999999", "#009E73"
gx, gy = np.meshgrid(np.linspace(-3, 3, 40), np.linspace(-3, 3, 40))
grid = np.column_stack([gx.ravel(), gy.ravel()])

fig, (a1, a2) = plt.subplots(2, 1, figsize=(4.8, 5.4), dpi=100)
fig.subplots_adjust(0.1, 0.05, 0.97, 0.92, hspace=0.38)
a1.scatter(x, y, color=GREY, s=22)
a1.axhline(y.mean(), color=ORANGE, ls="--", lw=1.5)
a1.set_xlim(0, 1)
a1.set_ylim(0, 6)
a1.set_xticks([])
a1.set_yticks([])
(line,) = a1.plot([], [], color=BLUE, lw=3)
t1 = a1.set_title("", fontsize=13)
mesh = a2.pcolormesh(gx, gy, np.zeros_like(gx), cmap="RdBu", vmin=0, vmax=1, alpha=0.35, shading="auto")
a2.scatter(*X[t == 0].T, color=ORANGE, s=18)
a2.scatter(*X[t == 1].T, color=BLUE, s=18)
(edge,) = a2.plot([], [], color="black", lw=2.5)
a2.set_xlim(-3, 3)
a2.set_ylim(-3, 3)
a2.set_xticks([])
a2.set_yticks([])
t2 = a2.set_title("", fontsize=13)


def at(hist, frame):
    u = np.clip((frame - HOLD) / MOVE, 0, 1)
    return hist[int((len(hist) - 1) * u ** 2.2)]


def draw(frame):
    w, b, loss = at(LH, frame)
    line.set_data([0, 1], [b, w + b])
    t1.set_text(f"line: error {loss:.2f} (always the mean: {BASE_MSE:.2f})")
    w2, b2, _, acc = at(CH, frame)
    mesh.set_array(m.sigmoid(grid @ w2 + b2).reshape(gx.shape))
    xs = np.array([-3.0, 3.0])
    edge.set_data(xs, -(w2[0] * xs + b2) / w2[1] if abs(w2[1]) > 1e-9 else [0, 0])
    t2.set_text(f"boundary: accuracy {acc:.2f} (guessing: {BASE_ACC:.2f})")
    return []


anim = FuncAnimation(fig, draw, frames=HOLD + MOVE + TAIL, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
