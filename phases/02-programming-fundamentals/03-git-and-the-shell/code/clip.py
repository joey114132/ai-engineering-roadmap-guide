# 레슨 02/03 클립: 커밋 네 개가 부모 id 를 품고 이어지다가 첫 커밋의 메시지만 고치면 뒤의 id 가 모두 바뀌는 것을 보여 준다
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

FPS, HOLD, APPEAR, GAP, FLIP = 12, 6, 6, 8, 6
NOTE, TRAIN = "start\n", "lr=0.05\n"
H = [({"notes.txt": NOTE}, "init"), ({"notes.txt": NOTE, "train.py": "lr=0.1\n"}, "add train"),
     ({"notes.txt": NOTE, "train.py": TRAIN}, "tune lr"), ({"notes.txt": NOTE, "train.py": TRAIN, "eval.py": "acc\n"}, "add eval")]
OLD = m.replay(H)
NEW = m.replay([(H[0][0], "first commit")] + H[1:])  # only the first message changes
BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "#999999"

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.02, 0.02, 0.98, 0.9)
ax.set_xlim(0, 9.9)
ax.set_ylim(0, 10)
ax.axis("off")
fig.text(0.5, 0.94, "each commit id includes its parent's id", ha="center", fontsize=13)
X = [0.2 + 2.4 * i for i in range(4)]
boxes = [ax.add_patch(FancyBboxPatch((x, 4.2), 2.1, 2.6, boxstyle="round,pad=0.05", fc="white", ec=GREY, lw=2)) for x in X]
ids = [ax.text(x + 1.05, 6.0, "", ha="center", fontsize=12, family="monospace") for x in X]
msgs = [ax.text(x + 1.05, 5.0, "", ha="center", fontsize=11) for x in X]
arrows = [ax.annotate("", xy=(X[i - 1] + 2.15, 5.5), xytext=(X[i] - 0.05, 5.5), arrowprops=dict(arrowstyle="-|>", color=GREY, lw=2)) for i in range(1, 4)]
for a in arrows:
    a.set_visible(False)
head = ax.text(X[0] + 1.05, 7.6, "HEAD", ha="center", fontsize=12, color=BLUE, fontweight="bold")
note = fig.text(0.5, 0.2, "", ha="center", fontsize=13)
count = fig.text(0.5, 0.11, "", ha="center", fontsize=13, color=ORANGE)


def draw(frame):
    k = frame - HOLD
    shown = min(max(k // APPEAR + 1, 0), 4) if k >= 0 else 0
    f = k - 4 * APPEAR - GAP  # frames since the rewrite began
    changed = min(max(f // FLIP + 1, 0), 4) if f >= 0 else 0
    for i in range(4):
        on = i < shown
        for a in arrows[i - 1:i] if i else []:
            a.set_visible(on)
        boxes[i].set_edgecolor(ORANGE if i < changed else BLUE if on else "white")
        ids[i].set_text((NEW if i < changed else OLD)[i][:7] if on else "")
        ids[i].set_color(ORANGE if i < changed else "black")
        msgs[i].set_text((("first commit" if i == 0 and changed else H[i][1])) if on else "")
    head.set_position((X[max(shown - 1, 0)] + 1.05, 7.6))
    note.set_text("edit the first commit's message" if f >= 0 else "four commits, each points to its parent")
    count.set_text(f"ids changed: {changed} of 4" if f >= 0 else "")
    return []


anim = FuncAnimation(fig, draw, frames=HOLD + 4 * APPEAR + GAP + 4 * FLIP + 12, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
