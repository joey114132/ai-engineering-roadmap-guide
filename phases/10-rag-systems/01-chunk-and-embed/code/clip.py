# 레슨 10/01 클립: 같은 글을 고정 길이와 문장 단위로 자르고, 질문과의 코사인 점수 막대가 자란다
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

T = m.clean(m.RAW)
N = len(T)
SENT = m.sentence_spans(T)
FIX, SNT = m.fixed_chunks(T, m.SIZE, m.OVERLAP), m.sentence_chunks(T, m.SIZE)
SC = {k: m.top_chunk(T, m.QUERY, ch)[1] for k, ch in (("fixed", FIX), ("sentence", SNT))}
ANS = m.answer_span(T)
FPS, STEP, BARS = 10, 6, 14  # one chunk every 0.6 s, then 1.4 s for the score bars
FRAMES = 10 + STEP * 8 + BARS + 10
RED, GREEN, GREY, BLUE = "#D55E00", "#009E73", "#999999", "#0072B2"


def cuts(c):
    return any(s < x < e for x in c for s, e in SENT)


fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.03, 0.03, 0.97, 0.9)
ax.set_xlim(-8, N + 8)
ax.set_ylim(-5.2, 3.6)
ax.axis("off")
fig.text(0.5, 0.95, "Same text, two ways to cut", ha="center", fontsize=14)
for i, (s, e) in enumerate(SENT):
    ax.add_patch(Rectangle((s, 2.0), e - s, 1.0, fc="#e8eef4" if i % 2 else "#d4e2ee", ec="white"))
    ax.text((s + e) / 2, 2.5, f"S{i + 1}", ha="center", va="center", fontsize=11)
ax.add_patch(Rectangle(ANS, 0, 0, fc="none"))
ax.add_patch(Rectangle((ANS[0], 2.0), ANS[1] - ANS[0], 1.0, fc="none", ec=GREEN, lw=2.5))
ax.text(N / 2, 3.35, "green outline: the sentence that answers the question", ha="center", fontsize=9.5, color=GREEN)
labels = {}
for name, y0 in (("fixed", 0.4), ("sentence", -1.9)):
    ax.text(-4, y0 + 1.25, {"fixed": "fixed size", "sentence": "whole sentences"}[name], fontsize=11, color="#333333", va="bottom")
    labels[name] = ax.text(N + 4, y0 + 1.25, "", fontsize=11, ha="right", va="bottom", color="#333333")
patches = []
for k, c in enumerate(FIX):
    patches.append((10 + STEP * k, "fixed", Rectangle((c[0], 0.4 + 0.5 * (k % 2) * 0.6), c[1] - c[0], 0.5, fc="none", ec=RED if cuts(c) else GREEN, lw=2.2), c))
for k, c in enumerate(SNT):
    patches.append((10 + STEP * (4 + k), "sentence", Rectangle((c[0], -1.9), c[1] - c[0], 0.9, fc="none", ec=RED if cuts(c) else GREEN, lw=2.2), c))
for _, _, p, _ in patches:
    p.set_visible(False)
    ax.add_patch(p)
fig.text(0.5, 0.215, f"question: {m.QUERY}", ha="center", fontsize=10.5, color="#333333")
bars = {}
for name, y in (("fixed", 0.13), ("sentence", 0.05)):
    bars[name] = fig.add_artist(Rectangle((0.34, y), 0, 0.045, transform=fig.transFigure, fc=RED if name == "fixed" else GREEN))
    fig.text(0.28, y + 0.022, {"fixed": "fixed size", "sentence": "whole sentences"}[name], ha="right", va="center", fontsize=10.5)
vals = {k: fig.text(0.3, 0.0, "", fontsize=10.5, va="center") for k in bars}


def draw(f):
    for start, name, p, c in patches:
        p.set_visible(f >= start)
    for name, ch in (("fixed", FIX), ("sentence", SNT)):
        done = sum(f >= st for st, n, _, _ in patches if n == name) == len(ch)
        labels[name].set_text(f"{m.cut_count(T, ch)} sentences cut" if done else f"{sum(f >= st for st, n, _, _ in patches if n == name)} chunks")
    u = min(max((f - (10 + STEP * 8)) / BARS, 0.0), 1.0)
    u = u * u * (3 - 2 * u)
    for name, y in (("fixed", 0.13), ("sentence", 0.05)):
        w = 0.5 * SC[name] * u
        bars[name].set_width(w)
        vals[name].set_position((0.34 + w + 0.01, y + 0.022))
        vals[name].set_text(f"{SC[name] * u:.2f}" if u > 0 else "")
    return []


anim = FuncAnimation(fig, draw, frames=FRAMES, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
