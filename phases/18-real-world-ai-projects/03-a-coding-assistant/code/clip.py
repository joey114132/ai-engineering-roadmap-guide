# 레슨 18/03 클립: 과제 여섯 개의 시도 칸이 차례로 열리며 실패는 주황 통과는 파랑으로 바뀌고 끝에 pass@1 과 pass@3 이 뜬다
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

FPS, PER = 12, 8
runs = m.run_all()
names = list(runs)
events = [(i, a, ok) for i, r in enumerate(runs.values()) for a, ok in enumerate(r)]  # one reveal per attempt, in order
p1, p3 = sum(r[0] for r in runs.values()), sum(any(r) for r in runs.values())

fig, ax = plt.subplots(figsize=(4.8, 3.6), dpi=100)
fig.subplots_adjust(0.03, 0.03, 0.97, 0.97)
ax.set_xlim(-2.6, 3.4)
ax.set_ylim(-1.6, len(names) + 0.9)
ax.axis("off")
ax.text(0.5, len(names) + 0.45, "attempt 1, 2, 3 for each bug", ha="center", fontsize=9, color="#555555")
cells = {}
for i, n in enumerate(names):
    y = len(names) - 1 - i
    ax.text(-0.2, y + 0.4, n, ha="right", va="center", fontsize=9)
    for a in range(3):
        cells[i, a] = (ax.add_patch(Rectangle((a * 1.05, y), 0.95, 0.8, fc="#eeeeee", ec="#bbbbbb")), ax.text(a * 1.05 + 0.475, y + 0.4, "", ha="center", va="center", fontsize=8, color="white"))
tally = ax.text(0.5, -1.0, "", ha="center", fontsize=11)


def draw(frame):
    k = min(frame // PER, len(events))  # events revealed so far
    for j, (i, a, ok) in enumerate(events):  # every cell is set each frame, so the mp4 pass does not start from the gif pass's last frame
        box, txt = cells[i, a]
        shown = j < k
        box.set_facecolor(("#0072B2" if ok else "#D55E00") if shown else "#eeeeee")
        txt.set_text(("pass" if ok else "fail") if shown else "")
    done = k == len(events)
    tally.set_text(f"pass@1 {p1} of {len(names)}   pass@3 {p3} of {len(names)}" if done else f"attempt {k} of {len(events)}")
    return []


frames = len(events) * PER + 2 * FPS
anim = FuncAnimation(fig, draw, frames=frames, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
