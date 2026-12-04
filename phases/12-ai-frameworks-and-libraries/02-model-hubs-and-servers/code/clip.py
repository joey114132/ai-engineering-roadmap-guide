# 레슨 12/02 클립: 같은 여섯 답을 정적 배칭과 연속 배칭이 GPU 슬롯에 채워 가는 모습을 시간에 따라 나란히 보여 준다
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

FPS, PER, HOLD = 12, 5, 14  # 5 frames per step
COLORS = ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9"]
PANELS = [("static batches", m.static(m.L, m.SLOTS)), ("continuous batching", m.continuous(m.L, m.SLOTS))]
T = max(m.total(s) for _, s in PANELS)

fig, axes = plt.subplots(2, 1, figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.1, 0.06, 0.97, 0.9, hspace=0.75)
bars, titles = [], []
for ax, (name, sched) in zip(axes, PANELS):
    ax.set_xlim(0, T)
    ax.set_ylim(-0.5, m.SLOTS - 0.5)
    ax.invert_yaxis()
    ax.set_yticks(range(m.SLOTS), [f"slot {i}" for i in range(m.SLOTS)], fontsize=10)
    ax.set_xticks(range(0, T + 1, 3))
    ax.tick_params(labelsize=10)
    ax.grid(False)
    titles.append(ax.set_title("", fontsize=11.5, loc="left"))
    row = []
    for i, (slot, t0, t1) in sched.items():
        work = Rectangle((t0, slot - 0.4), 0, 0.8, color=COLORS[i])
        idle = Rectangle((t0 + m.L[i], slot - 0.4), 0, 0.8, color="#dddddd", hatch="//", ec="#bbbbbb")
        ax.add_patch(work), ax.add_patch(idle)
        ax.text(t0 + 0.15, slot, f"{m.L[i]}", va="center", fontsize=9, color="white")
        row.append((i, work, idle))
    bars.append(row)
fig.text(0.5, 0.965, "same six replies, three slots (x = step)", ha="center", fontsize=12)


def draw(frame):
    t = min(frame / PER, T)
    for (name, sched), row, title in zip(PANELS, bars, titles):
        work_done, finished = 0.0, 0
        for i, work, idle in row:
            _, t0, t1 = sched[i]
            w = max(0.0, min(t, t0 + m.L[i]) - t0)
            work.set_width(w)
            work.set_visible(w > 0)
            idle.set_width(max(0.0, min(t, t1) - (t0 + m.L[i])))
            idle.set_visible(idle.get_width() > 0)
            work_done += w
            finished += t >= t1
        busy = work_done / (max(min(t, m.total(sched)), 1e-9) * m.SLOTS)  # the clock stops for a panel that has finished
        title.set_text(f"{name}: {finished} of {len(m.L)} done, busy {busy:.0%}")
    return []


anim = FuncAnimation(fig, draw, frames=T * PER + HOLD, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
