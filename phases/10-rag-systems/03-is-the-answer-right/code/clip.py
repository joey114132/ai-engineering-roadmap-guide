# 레슨 10/03 클립: 질문 다섯 개를 하나씩 채점하며 recall@1, recall@3, MRR, 충실도 막대가 누적된다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FFMpegWriter, FuncAnimation, PillowWriter
from matplotlib.patches import Rectangle

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

N, PER, FPS = len(m.QA), 12, 10
FRAMES = N * PER + 10
RANKS = [m.gold_rank(q, g) for q, g, _ in m.QA]
FAITH = [m.faithfulness(m.CORPUS[m.rank(q)[0]] + m.CHATTY, " ".join(m.CORPUS[i] for i in m.rank(q)[:3])) for q, _, _ in m.QA]
GREEN, RED, BLUE, GREY = "#009E73", "#D55E00", "#0072B2", "#999999"
METRICS = [("found at rank 1", lambda k: m.recall_at_k(RANKS[:k], 1), GREEN), ("found in top 3", lambda k: m.recall_at_k(RANKS[:k], 3), BLUE),
           ("MRR", lambda k: m.mrr(RANKS[:k]), BLUE), ("faithful, with an invented line", lambda k: sum(FAITH[:k]) / k, RED)]

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.02, 0.02, 0.98, 0.98)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")
title = ax.text(0.5, 0.95, "", ha="center", fontsize=13)
qtxt = ax.text(0.5, 0.875, "", ha="center", fontsize=11.5, color="#222222")
passages = [ax.text(0.05, 0.77 - 0.085 * j, "", fontsize=9.5, va="center", bbox=dict(boxstyle="round,pad=0.3", fc="#eef2f6", ec=GREY)) for j in range(3)]
verdict = ax.text(0.5, 0.5, "", ha="center", fontsize=11.5)
bars = []
for j, (name, _, col) in enumerate(METRICS):
    y = 0.37 - 0.085 * j
    ax.text(0.04, y + 0.012, name, fontsize=10, va="bottom")
    bars.append((ax.add_patch(Rectangle((0.04, y - 0.025), 0, 0.03, fc=col)), ax.text(0.04, y - 0.01, "", fontsize=10.5, va="center")))


def draw(f):
    i = min(f // PER, N - 1)
    local = f - i * PER if f < N * PER else PER
    q, gold, _ = m.QA[i]
    qtxt.set_text(f"Q{i + 1}: {q}?")
    title.set_text("RAG scorecard, running total")
    top = m.rank(q)[:3]
    for j, t in enumerate(passages):
        t.set_text(f"{m.CORPUS[top[j]][:48]}..." if local >= 2 else "")
        ok = top[j] == gold
        t.get_bbox_patch().set_edgecolor(GREEN if ok else GREY)
        t.get_bbox_patch().set_facecolor("#d5f0e6" if ok else "#eef2f6")
    verdict.set_text("" if local < 4 else (f"right passage at rank {RANKS[i]}" if RANKS[i] <= 3 else f"right passage at rank {RANKS[i]}: not in the top 3"))
    verdict.set_color(GREEN if RANKS[i] <= 3 else RED)
    for (bar, txt), (name, fn, col) in zip(bars, METRICS):
        prev = fn(i) if i else 0.0
        shown = fn(i + 1) if local >= 5 else prev  # bar and number snap together to the real running total
        bar.set_width(0.6 * shown)
        txt.set_position((0.04 + 0.6 * shown + 0.015, bar.get_y() + 0.015))
        txt.set_text(f"{shown:.3f}" if name == "MRR" else f"{shown:.2f}")
    return []


anim = FuncAnimation(fig, draw, frames=FRAMES, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
