# 레슨 03/02 클립: 두 모델의 평균 막대가 같다가 실행 하나하나가 점으로 떨어지면 B 만 위아래로 갈라지는 것을 보여 준다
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

FPS, HOLD, EACH = 12, 14, 4
BLUE, ORANGE = "#0072B2", "#D55E00"
G = m.group(m.read_table(m.CSV), "model", "acc")
V = [np.array(sorted(G["A"])), np.array(sorted(G["B"]))]
N = len(V[0])

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.16, 0.2, 0.96, 0.88)
ax.set_xlim(-0.6, 1.6)
ax.set_ylim(0.5, 1.05)
ax.set_xticks([0, 1], ["model A", "model B"])
ax.set_ylabel("accuracy")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
for i, c in enumerate((BLUE, ORANGE)):
    ax.bar(i, V[i].mean(), width=0.7, color=c, alpha=0.35)
    ax.text(i, 0.53, f"mean {V[i].mean():.2f}", ha="center", fontsize=12)
dots = [ax.scatter(np.empty(0), np.empty(0), s=110, color=c, zorder=3) for c in (BLUE, ORANGE)]
fig.text(0.5, 0.94, "same mean, same model?", ha="center", fontsize=13)
cap = fig.text(0.5, 0.08, "", ha="center", fontsize=13)


def draw(frame):
    k = min(max((frame - HOLD) // EACH + 1, 0), N) if frame >= HOLD else 0
    for i in range(2):
        xs = [i + (j - (N - 1) / 2) * 0.07 for j in range(k)]
        dots[i].set_offsets(np.c_[xs, V[i][:k]] if k else np.empty((0, 2)))
    if k == 0:
        cap.set_text("two bars of the same height")
        cap.set_color("black")
    else:
        cap.set_text(f"{k} of {N} runs shown each" if k < N else "B splits into two clusters")
        cap.set_color("#555555" if k < N else ORANGE)
    return []


anim = FuncAnimation(fig, draw, frames=HOLD + N * EACH + 14, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
