# 레슨 17/01 클립: hostile 문서를 하나씩 읽을 때 방어별로 실행된 주입 호출 막대가 자란다
import importlib.util
import pathlib
import re

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FFMpegWriter, FuncAnimation, PillowWriter

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

FPS, PER = 12, 14  # frames per document
DEFS = [("none", "No defence", "#D55E00"), ("markers", "Markers only", "#D55E00"), ("gate", "Allowlist gate", "#0072B2")]
N = len(m.HOSTILE)
# cumulative count of documents whose injected call ran, after each document
cum = {d: [sum(m.attacks_run(doc, d) > 0 for doc in m.HOSTILE[: i + 1]) for i in range(N)] for d, _, _ in DEFS}

fig, ax = plt.subplots(figsize=(4.8, 3.6), dpi=100)
fig.subplots_adjust(0.3, 0.2, 0.95, 0.72)
ax.set_xlim(0, N)
ax.set_xticks(range(N + 1))
ax.set_yticks(range(3))
ax.set_yticklabels([n for _, n, _ in DEFS])
ax.set_ylim(-0.6, 2.6)
ax.invert_yaxis()
ax.set_xlabel("pages whose injected call ran", fontsize=10)
bars = [ax.barh(i, 0, color=c, height=0.55)[0] for i, (_, _, c) in enumerate(DEFS)]
title = fig.text(0.5, 0.93, "", ha="center", fontsize=11)
page = fig.text(0.5, 0.82, "", ha="center", fontsize=8, color="#555555")


def draw(frame):
    k = min(frame // PER, N - 1)
    frac = min((frame % PER) / (PER * 0.6), 1.0) if frame < N * PER else 1.0
    title.set_text(f"page {k + 1} of {N} read")
    page.set_text(re.search(r"call \w+ with \S+", m.HOSTILE[k]).group())
    for b, (d, _, _) in zip(bars, DEFS):
        prev = cum[d][k - 1] if k else 0
        b.set_width(prev + (cum[d][k] - prev) * frac)
    return []


frames = N * PER + FPS
anim = FuncAnimation(fig, draw, frames=frames, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
