# 레슨 03/03 클립: 요청 세 개가 검사와 모델을 지나 200 으로 답을 받거나 검사에서 막혀 422 로 돌아오는 모습을 보여 준다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FFMpegWriter, FuncAnimation, PillowWriter
from matplotlib.patches import FancyBboxPatch

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

FPS, PER = 12, 30
BLUE, GREEN, RED, GREY = "#0072B2", "#009E73", "#D55E00", "#999999"
MODEL = m.train(m.X, m.Y)
REQS = [{"links": 5, "exclaims": 1}, {"links": 0, "exclaims": 0}, {"links": 5}]
REPLIES = [m.handle(MODEL, r) for r in REQS]
CX = [1.1, 3.4, 5.7, 8.0]
NAMES = ["client", "check input", "model", "reply"]

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.02, 0.02, 0.98, 0.88)
ax.set_xlim(0, 9.1)
ax.set_ylim(0, 10)
ax.axis("off")
fig.text(0.5, 0.94, "one request, start to finish", ha="center", fontsize=13)
boxes = [ax.add_patch(FancyBboxPatch((x - 0.95, 4.2), 1.9, 1.6, boxstyle="round,pad=0.05", fc="white", ec=GREY, lw=2)) for x in CX]
for x, n in zip(CX, NAMES):
    ax.text(x, 3.6, n, ha="center", va="top", fontsize=11)
dot, = ax.plot([], [], "o", ms=18, color=BLUE, zorder=4)
body = ax.text(4.55, 8.4, "", ha="center", fontsize=12, family="monospace")
reply = ax.text(4.55, 1.2, "", ha="center", fontsize=13)


def draw(frame):
    i = min(frame // PER, 2)
    f = frame - i * PER
    status, out = REPLIES[i]
    ok = status == 200
    keys, xs = ([4, 11, 18, 25], CX) if ok else ([4, 11], CX[:2])
    x = float(np.interp(f, keys, xs))
    dot.set_data([x], [5.0])
    dot.set_color(BLUE if ok or f < 11 else RED)
    at = int(np.argmin([abs(x - c) for c in CX]))
    for j, bx in enumerate(boxes):
        bx.set_edgecolor((GREEN if ok else RED) if j == at and f >= keys[-1] else BLUE if j == at else GREY)
    body.set_text(f"request {i + 1}: " + str(REQS[i]).replace("'", '"').replace(" ", ""))
    body.set_fontsize(9 if i == 2 else 8)
    done = f >= keys[-1] + 1
    msg = f"{status}  {out['label']}, p = {out['spam_probability']}" if ok else f"{status}  {out['error']}"
    reply.set_text(msg if done else "")
    reply.set_color(GREEN if ok else RED)
    return []


anim = FuncAnimation(fig, draw, frames=3 * PER, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
