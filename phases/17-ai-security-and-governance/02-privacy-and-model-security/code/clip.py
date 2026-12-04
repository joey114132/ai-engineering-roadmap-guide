# 레슨 17/02 클립: 로그 여섯 줄을 하나씩 redaction 하면서 적중과 오탐과 누락 막대가 자란다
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

FPS, PER = 12, 10
N = len(m.LOGS)
ROWS = [("caught", "Hidden", "#0072B2"), ("false_hits", "Damaged", "#D55E00"), ("missed", "Missed", "#555555")]


def upto(k):  # score over the first k lines
    old = m.LOGS
    m.LOGS = old[:k]
    try:
        return m.score()
    finally:
        m.LOGS = old


cum = [upto(k) for k in range(N + 1)]
fig, ax = plt.subplots(figsize=(4.8, 3.6), dpi=100)
fig.subplots_adjust(0.22, 0.2, 0.95, 0.7)
ax.set_xlim(0, max(c["caught"] for c in cum) + 1)
ax.set_xticks(range(0, int(ax.get_xlim()[1]) + 1))
ax.set_ylim(-0.6, 2.6)
ax.set_yticks(range(3))
ax.set_yticklabels([n for _, n, _ in ROWS])
ax.invert_yaxis()
ax.set_xlabel("log lines so far, counts", fontsize=10)
bars = [ax.barh(i, 0, color=c, height=0.55)[0] for i, (_, _, c) in enumerate(ROWS)]
title = fig.text(0.5, 0.93, "", ha="center", fontsize=11)
line = fig.text(0.5, 0.8, "", ha="center", fontsize=8, color="#555555")


def draw(frame):
    k = min(frame // PER, N - 1)
    frac = min((frame % PER) / (PER * 0.6), 1.0) if frame < N * PER else 1.0
    title.set_text(f"line {k + 1} of {N}")
    line.set_text(m.redact(m.LOGS[k][0]))
    for b, (key, _, _) in zip(bars, ROWS):
        b.set_width(cum[k][key] + (cum[k + 1][key] - cum[k][key]) * frac)
    return []


anim = FuncAnimation(fig, draw, frames=N * PER + FPS, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
