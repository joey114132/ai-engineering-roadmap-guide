# 레슨 08/01 클립: 문장이 한 단어씩 자라고, 단어마다 다음 단어 확률 막대에서 하나가 뽑힌다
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

FPS, PER = 12, 8   # 8 frames per word, 9 words: 6 s
BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "#999999"
T = 1.0
words, steps = m.generate("the", 9, T=T, seed=3)
N = len(steps)

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.22, 0.12, 0.96, 0.72)
txt = fig.text(0.5, 0.9, "", ha="center", fontsize=15, wrap=True)
fig.text(0.5, 0.8, f"next-word probabilities, temperature {T}", ha="center", fontsize=12, color="#555555")


def draw(frame):
    k, f = min(frame // PER, N - 1), frame % PER
    p = steps[k]
    ax.clear()
    grow = min(1.0, (f + 1) / 4)   # the bars grow for 4 frames, then the draw is shown
    picked = m.VOCAB.index(words[k + 1])
    colors = [ORANGE if (f >= 5 and i == picked) else BLUE for i in range(len(p))]
    ax.barh(m.VOCAB, [x * grow for x in p], color=colors)
    ax.set_xlim(0, 1.0)
    ax.invert_yaxis()
    ax.tick_params(labelsize=13)
    ax.set_xlabel("probability", fontsize=12)
    shown = words[:k + 2] if f >= 5 else words[:k + 1]
    txt.set_text(" ".join(shown))
    return []


anim = FuncAnimation(fig, draw, frames=N * PER, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
