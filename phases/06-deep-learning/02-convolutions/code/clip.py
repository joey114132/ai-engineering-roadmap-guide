# 레슨 06/02 클립: 3x3 커널이 이미지 위를 밀리며 한 칸씩 특징 지도를 채워 가는 모습
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FFMpegWriter, FuncAnimation, PillowWriter
from matplotlib.patches import Rectangle

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

FPS, HOLD = 12, 16
OUT = m.conv2d(m.IMG, m.V)
P = m.patches(m.IMG, 3)
N = OUT.shape[0]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(4.8, 3.0), dpi=100)
fig.subplots_adjust(0.03, 0.2, 0.97, 0.85)
a1.imshow(m.IMG, cmap="gray", vmin=0, vmax=1.4)
a2.imshow(np.full_like(OUT, np.nan), cmap="RdBu_r", vmin=-3, vmax=3)
a1.set_title("image", fontsize=12)
a2.set_title("feature map", fontsize=12)
for ax in (a1, a2):
    ax.set_xticks([])
    ax.set_yticks([])
box = Rectangle((-0.5, -0.5), 3, 3, fill=False, ec="#0072B2", lw=3)
a1.add_patch(box)
heat = a2.images[0]
cells = [[a2.text(j, i, "", ha="center", va="center", fontsize=8) for j in range(N)] for i in range(N)]
txt = fig.text(0.5, 0.08, "", ha="center", fontsize=13, color="#0072B2")


def draw(f):
    k = min(max(f - HOLD // 2, 0), N * N - 1)
    i, j = divmod(k, N)
    box.set_xy((j - 0.5, i - 0.5))
    shown = np.full_like(OUT, np.nan)
    shown.ravel()[:k + 1] = OUT.ravel()[:k + 1]
    heat.set_data(shown)
    for q, c in enumerate(sum(cells, [])):
        c.set_text(f"{OUT.ravel()[q]:.0f}" if q <= k else "")
    txt.set_text(f"window x kernel = {P[k] @ m.V.ravel():.0f}")
    return []


anim = FuncAnimation(fig, draw, frames=N * N + HOLD, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
