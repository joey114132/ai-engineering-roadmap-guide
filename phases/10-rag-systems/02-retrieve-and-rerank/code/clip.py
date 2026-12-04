# 레슨 10/02 클립: 문서 일곱 줄이 의미 검색, 키워드 검색, 합치기, 재정렬 순서로 자리를 바꾼다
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

Q, D = m.QUERY, m.DOCS
dense, bm = m.dense_rank(Q, D), m.bm25_rank(Q, D)
fused = m.rrf([dense, bm])
final = m.rerank(Q, D, fused[:4]) + fused[4:]
STAGES = [("1  meaning search", dense), ("2  keyword search", bm), ("3  fused", fused), ("4  reranked", final)]
FPS, HOLD, MOVE = 10, 14, 8
FRAMES = HOLD + (HOLD + MOVE) * 3
GREEN, RED, GREY = "#009E73", "#D55E00", "#999999"
COLOR = {0: GREEN, 3: RED}

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.02, 0.02, 0.98, 0.84)
ax.set_xlim(0, 1)
ax.set_ylim(-7.6, 0.6)
ax.axis("off")
fig.text(0.5, 0.94, f'question: "{Q}"', ha="center", fontsize=13)
title = fig.text(0.5, 0.875, "", ha="center", fontsize=14, color="#333333")
rows = []
for i, doc in enumerate(D):
    t = ax.text(0.09, 0, f"[{i}] {doc[:22]}...", fontsize=9.5, va="center", color="#222222",
                bbox=dict(boxstyle="round,pad=0.35", fc="#eef2f6" if i not in COLOR else ("#d5f0e6" if i == 0 else "#fadccc"), ec=COLOR.get(i, GREY), lw=1.6))
    rows.append(t)
note = fig.text(0.5, 0.025, "", ha="center", fontsize=11, color="#333333")


def pos(f):
    """Which two stages we are between and how far, with each hold followed by a smooth slide."""
    f -= HOLD // 2
    k = 0
    while k < 3 and f >= HOLD + MOVE:
        f, k = f - HOLD - MOVE, k + 1
    u = 0.0 if f < HOLD or k == 3 else (f - HOLD) / MOVE
    return k, u * u * (3 - 2 * u)


def draw(f):
    k, u = pos(max(f, HOLD // 2))
    a, b = STAGES[k][1], STAGES[min(k + 1, 3)][1]
    for i, t in enumerate(rows):
        y = -(a.index(i) * (1 - u) + b.index(i) * u) - 0.5
        up = b.index(i) < a.index(i)  # rows moving up slide out to the right so rows moving down never pass through them
        t.set_position((0.04 + (0.5 * np.sin(np.pi * u) if up else 0.0), y * 1.05))
        t.set_zorder(3 if up else 2)
    s = STAGES[k + 1 if u > 0.5 else k]
    title.set_text(s[0])
    note.set_text(f"top of this list: doc {s[1][0]}" + ("  (the right one)" if s[1][0] == 0 else "  (a different code)"))
    return []


anim = FuncAnimation(fig, draw, frames=FRAMES, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
