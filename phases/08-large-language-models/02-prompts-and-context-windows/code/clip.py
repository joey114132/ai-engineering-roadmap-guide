# 레슨 08/02 클립: 메시지가 하나씩 도착하며 창 밖으로 밀려나고, 마지막에 고정한 사실만 살아남는다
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

FPS, PER, BUDGET = 12, 4, 40
BLUE, ORANGE, GREEN, GREY = "#0072B2", "#D55E00", "#009E73", "#cccccc"
MSGS = m.chat()
N = len(MSGS)
HOLD = 24   # after the last message: first the plain window, then the pinned one

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.04, 0.04, 0.96, 0.78)
head = fig.text(0.5, 0.93, "", ha="center", fontsize=14)
sub = fig.text(0.5, 0.85, "", ha="center", fontsize=13)


def draw(frame):
    pinned = frame >= N * PER + HOLD // 2
    k = min(N, frame // PER + 1)
    msgs = m.pin(MSGS[:k], "Customer order number is 4417 .") if pinned else MSGS[:k]
    kept, used = m.fit(msgs, BUDGET)
    ax.clear()
    ax.set_xlim(0, 12)
    ax.set_ylim(N + 0.5, -0.5)
    ax.axis("off")
    for i, msg in enumerate(msgs):
        alive = any(msg is x for x in kept)
        color = GREEN if i == 0 else (ORANGE if i == 1 else BLUE)
        ax.barh(i, m.count(msg["content"]), color=color if alive else ("#f3c9ae" if i == 1 else GREY), height=0.8)
        ax.text(m.count(msg["content"]) + 0.2, i, ("kept" if alive else "dropped" + (": the order number" if i == 1 else "")), va="center", fontsize=10, color="#555")
    head.set_text(f"window budget {BUDGET} words, used {used}")
    if k == N:
        sub.set_text(f"answer: {m.answer(kept)}" + ("   (fact pinned in system)" if pinned else ""))
        sub.set_color(GREEN if m.answer(kept) != "I don't know" else ORANGE)
    else:
        sub.set_text("a new message arrives" if frame % PER < 3 else "oldest ones leave first")
        sub.set_color("#555555")
    return []


total = N * PER + HOLD
anim = FuncAnimation(fig, draw, frames=total, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size, total / FPS)
