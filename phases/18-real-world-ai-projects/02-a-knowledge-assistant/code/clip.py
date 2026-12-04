# 레슨 18/02 클립: 질문을 던지면 조각마다 가까움 점수 막대가 자라 가장 가까운 조각이 답으로 뽑히고 범위 밖 질문에서는 막대가 꺼진다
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

FPS, GROW, HOLD, SWAP = 12, 30, 18, 24
ix = m.build_index(200)
labels = [f"{s}#{i}" for s, i, _ in ix["items"]]
Q1, Q2 = "How many days until my refund after the kettle arrives?", m.OUTSIDE  # a question that several chunks half-match
s1 = np.array(ix["mat"] @ m.embed(Q1, ix["index"], ix["idf"]))
s2 = np.array(ix["mat"] @ m.embed(Q2, ix["index"], ix["idf"]))
a1, a2 = m.answer(ix, Q1), m.answer(ix, Q2)
top = int(np.argmax(s1))

fig, ax = plt.subplots(figsize=(4.8, 3.6), dpi=100)
fig.subplots_adjust(0.25, 0.1, 0.95, 0.74)
ax.set_xlim(0, 0.3)
ax.set_ylim(-0.6, len(labels) - 0.4)
ax.set_yticks(range(len(labels)), labels, fontsize=8)
ax.invert_yaxis()
ax.tick_params(axis="x", labelsize=8)
bars = ax.barh(range(len(labels)), np.zeros(len(labels)), color="#999999", height=0.7)
ax.axvline(0.15, color="#555555", ls="--", lw=1)
ax.text(0.155, len(labels) - 0.6, "floor 0.15", fontsize=8, color="#555555", va="bottom")
q = fig.text(0.5, 0.93, "", ha="center", fontsize=8)
res = fig.text(0.5, 0.8, "", ha="center", fontsize=9, color="#0072B2")


def smooth(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


def draw(frame):
    if frame < GROW + HOLD:
        scores, who = s1 * smooth(frame / GROW), Q1
        done = frame >= GROW
        res.set_text(f"best chunk: {labels[top]} score {s1[top]:.2f}" if done else "")
    else:
        t = smooth((frame - GROW - HOLD) / SWAP)
        scores, who = s1 * (1 - t) + s2 * t, Q2 if t > 0.5 else Q1
        res.set_text(f"answer: {a2}" if frame >= GROW + HOLD + SWAP else "")
    q.set_text(who)
    for i, (b, v) in enumerate(zip(bars, scores)):
        b.set_width(v)
        b.set_color("#0072B2" if i == top and who == Q1 and frame >= GROW else "#999999")
    return []


frames = GROW + HOLD + SWAP + 2 * FPS
anim = FuncAnimation(fig, draw, frames=frames, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size, a1[-12:])
