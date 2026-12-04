# 레슨 04/01 클립: 지저분한 표가 네 단계를 거쳐 정리되고 아래 숫자가 main.py 값대로 바뀐다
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

ST = m.stages(m.RAW)
NAMES = ["raw table", "step 1: repeats dropped", "step 2: text to numbers", "step 3: impossible ages blanked", "step 4: one spelling per city"]
KEEP = [i for i, r in enumerate(m.RAW) if r not in m.RAW[:i]]  # slots that survive the repeat step
FPS, HOLD = 12, 14
BLUE, ORANGE, GREEN, GREY = "#0072B2", "#D55E00", "#009E73", "#999999"
COLS = ["id", "age", "city"]
XS = [0.5, 1.7, 3.1]

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.02, 0.02, 0.98, 0.98)
ax.set_xlim(0, 5)
ax.set_ylim(0, 10)
ax.axis("off")
title = ax.text(2.5, 9.5, "", ha="center", fontsize=15, weight="bold")
for x, c in zip(XS, COLS):
    ax.text(x, 8.6, c, fontsize=14, color=GREY)
cells = {(i, j): ax.text(XS[j], 7.7 - i * 0.95, "", fontsize=15, va="center") for i in range(6) for j in range(3)}
bgs = [ax.add_patch(Rectangle((0.3, 7.25 - i * 0.95), 4.4, 0.9, color="white", zorder=0)) for i in range(6)]
foot = ax.text(2.5, 0.9, "", ha="center", fontsize=14)


def show(v):
    return "(blank)" if v is None else (f"{v:g}" if isinstance(v, float) else str(v))


def draw(frame):
    s = min(frame // HOLD, 4)
    rows = ST[s]
    slots = list(range(6)) if s == 0 else KEEP
    title.set_text(NAMES[s])
    for i in range(6):
        row = rows[slots.index(i)] if i in slots else None
        for j, c in enumerate(COLS):
            t = cells[(i, j)]
            t.set_text("" if row is None else show(row[c]) if j else str(row[c]))
            if row is None:
                t.set_text("repeat removed" if j == 0 else "")
                t.set_color(GREY)
                continue
            was = ST[s - 1][(list(range(6)) if s == 1 else KEEP).index(i)] if s else row
            changed = was[c] != row[c]
            t.set_color(GREEN if changed else ("#bbbbbb" if row[c] is None else "black"))
            if row[c] is None:
                t.set_text("(blank)")
        bgs[i].set_color("#fde9e0" if row is None and s else "white")
    me = m.metrics(rows)
    foot.set_text(f"rows {me['rows']}   missing ages {me['missing_ages']}   city spellings {me['spellings']}")
    return []


anim = FuncAnimation(fig, draw, frames=5 * HOLD, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
