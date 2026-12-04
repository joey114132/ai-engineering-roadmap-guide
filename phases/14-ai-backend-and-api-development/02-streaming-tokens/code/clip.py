# 레슨 14/02 클립: 같은 답을 통째로 보내면 1.3초에 한꺼번에 뜨고 스트리밍하면 0.35초부터 토큰이 하나씩 쌓인다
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

WORDS = "Streaming lets a reader start on the first words while the model is still writing the rest of the answer".split()
TOKENS = [w if i == 0 else " " + w for i, w in enumerate(WORDS)]
N, START, PER = len(TOKENS), 0.3, 0.05
FIRST, TOTAL = m.timeline(N, START, PER)
GOT = list(m.parse_sse([m.sse(TOKENS)]))  # what the browser would rebuild from the byte stream
assert GOT == TOKENS and N == 20
FPS, SWEEP, HOLD = 12, 56, 20
BLUE, ORANGE = "#0072B2", "#D55E00"

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.04, 0.04, 0.96, 0.96)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")
clock = ax.text(0.5, 0.95, "", ha="center", fontsize=16)
ax.text(0.04, 0.84, "send everything at the end", fontsize=12, color=ORANGE)
ax.text(0.04, 0.45, "stream each token", fontsize=12, color=BLUE)
ax.add_patch(plt.Rectangle((0.03, 0.56), 0.94, 0.25, fill=False, edgecolor=ORANGE, linewidth=2))
ax.add_patch(plt.Rectangle((0.03, 0.17), 0.94, 0.25, fill=False, edgecolor=BLUE, linewidth=2))
box_a = ax.text(0.06, 0.78, "", fontsize=12, va="top", linespacing=1.5)
box_b = ax.text(0.06, 0.39, "", fontsize=12, va="top", linespacing=1.5)
note = ax.text(0.5, 0.07, "", ha="center", fontsize=12.5)


def wrap(toks, per_line=5):
    return "\n".join("".join(toks[i:i + per_line]).strip() for i in range(0, len(toks), per_line))


def draw(frame):
    t = TOTAL * min(frame, SWEEP) / SWEEP
    seen = sum(START + PER * (k + 1) <= t + 1e-9 for k in range(N))
    clock.set_text(f"t = {t:.2f} s")
    box_a.set_text(wrap(TOKENS) if t >= TOTAL - 1e-9 else "")
    box_b.set_text(wrap(TOKENS[:seen]))
    note.set_text(f"first text: {FIRST:.2f} s with streaming, {TOTAL:.2f} s without" if frame >= SWEEP else "")
    return []


anim = FuncAnimation(fig, draw, frames=SWEEP + HOLD, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
