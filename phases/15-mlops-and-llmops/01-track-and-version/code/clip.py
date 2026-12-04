# 레슨 15/01 클립: 학습률 여섯 개의 실행이 차례로 돌며 손실 곡선이 그려지고, 지금까지의 최고 실행이 바뀌는 모습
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

FPS, DRAW, HOLD = 12, 8, 2  # per run: 8 frames of drawing, 2 frames of rest; 6 runs, then 12 frames at the end
BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "#999999"
hists = [m.train(lr) for lr in m.LRS]
N = len(hists[0])
RUN = DRAW + HOLD

fig, ax = plt.subplots(figsize=(4.8, 4.2), dpi=100)
fig.subplots_adjust(0.16, 0.26, 0.96, 0.84)
ax.set_yscale("log")
ax.set_xlim(0, N - 1)
ax.set_ylim(3e-3, 1e12)
ax.set_xlabel("training step", fontsize=11)
ax.set_ylabel("loss (log scale)", fontsize=11)
ax.spines[["top", "right"]].set_visible(False)
lines = [ax.plot([], [], color=GREY, lw=1.4)[0] for _ in hists]
head = fig.text(0.5, 0.92, "", ha="center", fontsize=14)
foot = fig.text(0.5, 0.03, "", ha="center", fontsize=14, color=ORANGE)


def draw(frame):
    k, f = divmod(frame, RUN)
    k = min(k, len(hists))
    for i, ln in enumerate(lines):
        upto = N if i < k else int(N * min(f + 1, DRAW) / DRAW) if i == k else 0
        ln.set_data(range(upto), hists[i][:upto])
        ln.set_color(BLUE if i == k else GREY)
    done = [i for i in range(len(hists)) if i < k or (i == k and f >= DRAW - 1)]
    if k < len(hists):
        head.set_text(f"run {k + 1}: lr = {m.LRS[k]}, loss = {hists[k][-1]:.3g}" if f >= DRAW - 1 else f"run {k + 1}: lr = {m.LRS[k]}")
    else:
        head.set_text("6 runs logged")
    if done:
        b = min(done, key=lambda i: hists[i][-1])
        foot.set_text(f"best so far: lr = {m.LRS[b]}, loss = {hists[b][-1]:.3g}")
        for i, ln in enumerate(lines):
            if i == b and k >= len(hists):
                ln.set_color(ORANGE)
                ln.set_linewidth(3)
    return []


anim = FuncAnimation(fig, draw, frames=RUN * len(hists) + 12, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
