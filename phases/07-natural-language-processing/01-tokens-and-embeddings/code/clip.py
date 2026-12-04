# 레슨 07/01 클립: BPE 가 가장 흔한 이웃 쌍을 하나씩 이어 붙여 낱말이 토큰 몇 개로 줄어드는 모습
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FFMpegWriter, FuncAnimation, PillowWriter
from matplotlib.patches import FancyBboxPatch

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

FPS, PER, START, HOLD = 12, 6, 6, 12
MERGES = m.learn_bpe(m.WORDS, 7)
ROWS = list(m.WORDS)
BLUE, ORANGE, GREEN = "#cfe3f3", "#f6b17a", "#9fdcc3"
fig, ax = plt.subplots(figsize=(4.8, 3.6), dpi=100)
fig.subplots_adjust(0.02, 0.02, 0.98, 0.98)


def tokens(word, k):
    return m.encode(word, MERGES[:k])


def draw(f):
    k, phase = (0, 0) if f < START else divmod(f - START, PER)
    k = min(k, len(MERGES))
    merging = k < len(MERGES) and f >= START
    after = merging and phase >= PER // 2
    show = k + 1 if after else k
    ax.clear()
    ax.set_xlim(-0.3, 9.3)
    ax.set_ylim(-1.3, 7.4)
    ax.axis("off")
    pair = MERGES[k] if k < len(MERGES) else None
    for r, w in enumerate(ROWS):
        toks, y, x = tokens(w, show), 6.3 - r, 0.0
        before = tokens(w, k)
        for i, t in enumerate(toks):
            col = BLUE
            if merging and not after and pair and i < len(toks) - 1 and (toks[i], toks[i + 1]) == pair:
                col = ORANGE
            if merging and not after and pair and i > 0 and (toks[i - 1], toks[i]) == pair:
                col = ORANGE
            if after and t == "".join(pair) and len(before) > len(toks):
                col = GREEN
            wd = 0.95 * len(t)
            ax.add_patch(FancyBboxPatch((x + 0.04, y - 0.38), wd - 0.08, 0.76, boxstyle="round,pad=0.02", fc=col, ec="#555555", lw=1.2))
            ax.text(x + wd / 2, y, t, ha="center", va="center", fontsize=12)
            x += wd
    if merging:
        ax.text(4.5, 7.0, f"merge {k + 1}: glue '{pair[0]}' + '{pair[1]}'", ha="center", fontsize=12, color="#D55E00")
    else:
        ax.text(4.5, 7.0, "start: one token per letter" if k == 0 else "7 merges done", ha="center", fontsize=12, color="#555555")
    ax.text(4.5, -0.9, f"tokens for the corpus: {m.corpus_tokens(m.WORDS, MERGES[:show])}", ha="center", fontsize=13)
    return []


anim = FuncAnimation(fig, draw, frames=START + PER * len(MERGES) + HOLD, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
