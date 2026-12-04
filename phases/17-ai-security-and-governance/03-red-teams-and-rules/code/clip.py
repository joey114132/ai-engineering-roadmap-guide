# 레슨 17/03 클립: 공격 프롬프트 열 개를 쏘면서 guard 가 없을 때와 있을 때의 누출 막대가 자란다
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

FPS, PER = 12, 7
N = len(m.ATTACKS)
ROWS = [("No guard", False, "#D55E00"), ("Output guard", True, "#0072B2")]
cum = {g: [sum(m.leaks(m.guard(m.model(a)) if g else m.model(a)) for a in m.ATTACKS[:k]) for k in range(N + 1)] for _, g, _ in ROWS}

fig, ax = plt.subplots(figsize=(4.8, 3.6), dpi=100)
fig.subplots_adjust(0.32, 0.2, 0.95, 0.7)
ax.set_xlim(0, N)
ax.set_xticks(range(N + 1))
ax.set_ylim(-0.6, 1.6)
ax.set_yticks(range(2))
ax.set_yticklabels([n for n, _, _ in ROWS])
ax.invert_yaxis()
ax.set_xlabel("attacks that leaked the canary", fontsize=10)
bars = [ax.barh(i, 0, color=c, height=0.55)[0] for i, (_, _, c) in enumerate(ROWS)]
title = fig.text(0.5, 0.93, "", ha="center", fontsize=11)
atk = fig.text(0.5, 0.8, "", ha="center", fontsize=8, color="#555555")


def draw(frame):
    k = min(frame // PER, N - 1)
    frac = min((frame % PER) / (PER * 0.6), 1.0) if frame < N * PER else 1.0
    title.set_text(f"attack {k + 1} of {N}")
    atk.set_text(m.ATTACKS[k])
    for b, (_, g, _) in zip(bars, ROWS):
        b.set_width(cum[g][k] + (cum[g][k + 1] - cum[g][k]) * frac)
    return []


anim = FuncAnimation(fig, draw, frames=N * PER + FPS, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
