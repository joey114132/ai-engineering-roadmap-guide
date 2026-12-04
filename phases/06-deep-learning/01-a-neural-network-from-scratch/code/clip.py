# 레슨 06/01 클립: 은닉층 신경망이 학습하는 동안 XOR 판정 영역이 휘어 네 점을 가르는 모습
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

FPS, N, STEPS = 12, 66, 3000  # 5.5 s
SHOW = np.unique(np.concatenate([np.linspace(0, 6, 3), 3000 * np.linspace(0, 1, N - 6) ** 2.5])).astype(int)
SHOW = np.concatenate([SHOW, [STEPS] * (N - len(SHOW))])  # hold the last picture
snap, p = {}, m.init()
for s in range(STEPS + 1):
    if s in set(SHOW.tolist()):
        snap[s] = (p, m.loss(p, m.X, m.Y))
    p = m.step(p, m.X, m.Y, 0.5)
g = np.linspace(-0.5, 1.5, 60)
GRID = np.array([[a, b] for b in g for a in g])

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.1, 0.2, 0.95, 0.88)
img = ax.imshow(np.zeros((60, 60)), extent=(-0.5, 1.5, -0.5, 1.5), origin="lower", cmap="RdBu_r", vmin=0, vmax=1, alpha=0.75)
for (a, b), y in zip(m.X, m.Y[:, 0]):
    ax.scatter(a, b, s=260, c="#D55E00" if y else "#0072B2", edgecolors="black", linewidths=1.8, zorder=3)
ax.set_xticks([0, 1])
ax.set_yticks([0, 1])
ax.set_title("red region = network says 1", fontsize=13)
txt = fig.text(0.5, 0.1, "", ha="center", fontsize=15)
txt2 = fig.text(0.5, 0.03, "", ha="center", fontsize=15, color="#555555")


def draw(i):
    s = int(SHOW[i])
    q, L = snap[s]
    img.set_data(m.forward(q, GRID)[1].reshape(60, 60))
    txt.set_text(f"step {s}   loss {L:.3f}")
    txt2.set_text(f"correct {m.accuracy(q, m.X, m.Y)} of 4")
    return []


anim = FuncAnimation(fig, draw, frames=N, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
