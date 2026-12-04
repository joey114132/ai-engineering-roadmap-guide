# 레슨 07/03 클립: 질의에 낱말을 하나씩 더할 때 TF-IDF 검색 순위가 다시 정렬되는 모습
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

FPS, HOLD, MOVE = 12, 12, 12
QUERIES = ["refund", "refund card", "refund card invoice"]
NAMES = ["refund policy", "reset password", "update card", "app crashes", "cancel subscription", "upload file"]
SCORES = [dict(m.search(q, m.DOCS)) for q in QUERIES]
RANK = [{d: r for r, (d, _) in enumerate(m.search(q, m.DOCS))} for q in QUERIES]
BLUE, ORANGE = "#0072B2", "#D55E00"
fig, ax = plt.subplots(figsize=(4.8, 3.4), dpi=100)
fig.subplots_adjust(0.3, 0.1, 0.96, 0.8)


def draw(f):
    seg, t = divmod(f, HOLD + MOVE)
    seg = min(seg, 2)
    e = 0.0 if seg == 2 or t < HOLD else (t - HOLD + 1) / MOVE
    e = e * e * (3 - 2 * e)  # ease between two rankings
    nxt = min(seg + 1, 2)
    ax.clear()
    ax.set_xlim(0, 0.8)
    ax.set_ylim(5.6, -0.6)
    ax.set_yticks([])
    ax.tick_params(axis="x", labelsize=8)
    for d, name in enumerate(NAMES):
        y = RANK[seg][d] * (1 - e) + RANK[nxt][d] * e
        s = SCORES[seg][d] * (1 - e) + SCORES[nxt][d] * e
        ax.barh(y, s, 0.7, color=ORANGE if y < 0.5 else BLUE)
        ax.text(-0.02, y, name, ha="right", va="center", fontsize=9)
        ax.text(s + 0.01, y, f"{s:.2f}", va="center", fontsize=9)
    fig.suptitle(f'query: "{QUERIES[nxt if e > 0.5 else seg]}"', fontsize=12, y=0.95)
    return []


anim = FuncAnimation(fig, draw, frames=3 * HOLD + 2 * MOVE, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
