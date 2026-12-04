# 레슨 02/01 클립: 낱말이 하나씩 들어올 때 낱말별 막대가 자라고 순위가 서로 자리를 바꾸는 것을 보여 준다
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

FPS, PER, K = 12, 2, 5  # 2 frames per arriving word
WORDS = m.TEXT.split()
UNIQUE = list(dict.fromkeys(WORDS))
BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "#bbbbbb"


def rank_of(n):
    """For the first n words: each word's row (0 = top) from the same ordering top_k uses."""
    c = m.count_words(WORDS[:n])
    order = sorted(c, key=lambda w: (-c[w], w))
    return c, {w: order.index(w) for w in order}


fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.2, 0.2, 0.94, 0.84)
ax.set_xlim(0, 9)
ax.set_ylim(K - 0.4, -0.8)
ax.set_xlabel("times seen")
ax.set_yticks([])
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
bars = {w: ax.barh(0, 0, height=0.7, color=GREY)[0] for w in UNIQUE}
names = {w: ax.text(-0.15, 0, w, ha="right", va="center", fontsize=13) for w in UNIQUE}
nums = {w: ax.text(0.1, 0, "", va="center", fontsize=12, color="white") for w in UNIQUE}
fig.text(0.5, 0.93, "top 5 of the words so far", ha="center", fontsize=14)
cur = fig.text(0.5, 0.02, "", ha="center", fontsize=14, color=ORANGE)


def draw(frame):
    n = min(frame // PER + 1, len(WORDS))
    t = (frame % PER + 1) / PER if frame // PER < len(WORDS) else 1.0
    c1, r1 = rank_of(n)
    c0, r0 = rank_of(max(n - 1, 1))
    for w in UNIQUE:
        seen = w in c1
        row = r1[w] if seen else K + 1
        row0 = r0.get(w, row) if n > 1 else row
        y = row0 + (row - row0) * t
        count = c0.get(w, 0) + (c1.get(w, 0) - c0.get(w, 0)) * t
        b = bars[w]
        b.set_y(y - 0.35)
        b.set_width(count)
        b.set_color(ORANGE if w == WORDS[n - 1] else BLUE)
        names[w].set_position((-0.15, y))
        names[w].set_text(w if seen and row < K else "")
        nums[w].set_position((0.1, y))
        nums[w].set_text(str(c1[w]) if seen and row < K and count >= 1 else "")
    cur.set_text(f'word {n} of {len(WORDS)}: "{WORDS[n - 1]}"')
    return []


anim = FuncAnimation(fig, draw, frames=PER * len(WORDS) + 12, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
