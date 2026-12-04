# 레슨 15/02 클립: 실시간 창의 분포가 기준 분포에서 오른쪽으로 밀려나고 PSI 막대가 문턱을 넘어 경보가 켜지는 모습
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

FPS, MOVE, HOLD = 12, 3, 3  # per window: 3 frames sliding from the last window's histogram, 3 frames resting
BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "#999999"
ref, windows = m.make_stream()
rows = m.watch(ref, windows)
edges = np.linspace(-4, 6, 41)
dens = lambda xs: np.histogram(xs, bins=edges)[0] / len(xs)  # noqa: E731  share of the window in each bin, so heights sum to 1
H = [dens(w) for w in windows]
H_REF = dens(ref)
W = len(windows)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.18, 0.1, 0.96, 0.9, hspace=0.55)
ax1.stairs(H_REF, edges, color=GREY, lw=2)
bars = ax1.stairs(H[0], edges, fill=True, color=BLUE, alpha=0.6)
ax1.set_ylim(0, max(H_REF.max(), *(h.max() for h in H)) * 1.15)
ax1.set_xlim(-4, 6)
ax1.set_xlabel("feature value", fontsize=11)
ax1.set_ylabel("share", fontsize=11)
ax1.spines[["top", "right"]].set_visible(False)
ax2.axhline(m.THRESHOLD, color=GREY, ls="--", lw=1.4)
ax2.set_xlim(-0.6, W - 0.4)
ax2.set_xticks(range(0, W, 2))
ax2.set_ylim(0, 4.3)
ax2.set_xlabel("live window", fontsize=11)
ax2.set_ylabel("PSI", fontsize=11)
ax2.spines[["top", "right"]].set_visible(False)
pbars = ax2.bar(range(W), [0] * W, color=BLUE)
head = fig.text(0.5, 0.94, "", ha="center", fontsize=14)


def draw(frame):
    w, f = divmod(frame, MOVE + HOLD)
    w = min(w, W - 1)
    t = min((f + 1) / MOVE, 1.0)
    prev = H[w - 1] if w else H[0]
    bars.set_data(prev + (H[w] - prev) * t, edges)
    for i, b in enumerate(pbars):
        done = i < w or (i == w and t >= 1)
        b.set_height(rows[i]["psi"] if done else 0)
        b.set_color(ORANGE if rows[i]["alert"] else BLUE)
    r = rows[w]
    head.set_text(f"window {w}: PSI {r['psi']:.2f}" + ("  ALERT" if r["alert"] and t >= 1 else ""))
    head.set_color(ORANGE if r["alert"] and t >= 1 else "black")
    return []


anim = FuncAnimation(fig, draw, frames=(MOVE + HOLD) * W + 6, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
