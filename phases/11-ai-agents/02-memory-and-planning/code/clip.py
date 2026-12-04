# 레슨 11/02 클립: 계획의 단계가 의존 순서대로 켜지다 train 이 한 번 실패하고 다시 돌아 성공하며, 기억 점수 막대가 함께 나온다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FFMpegWriter, FuncAnimation, PillowWriter
from matplotlib.patches import FancyBboxPatch, Rectangle

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

TRACE = m.run_plan(m.PLAN, m.actions(fail_train=1))
Q = "which language does the user prefer for scripts"
SCORES = sorted(m.Memory(m.FACTS).scores(Q, 4), reverse=True)
POS = {"load": (0.38, 0.82), "clean": (0.1, 0.7), "stats": (0.66, 0.7), "train": (0.1, 0.58), "report": (0.38, 0.46)}
PER, FPS = 14, 10
FRAMES = PER * len(TRACE) + 12
GREEN, RED, GREY, BLUE, WAIT = "#009E73", "#D55E00", "#999999", "#0072B2", "#dddddd"

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.02, 0.02, 0.98, 0.98)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")
ax.text(0.5, 0.955, "Plan runs, memory recalls", ha="center", fontsize=13)
boxes = {}
for step, (x, y) in POS.items():
    for d in m.PLAN[step]:
        dx, dy = POS[d]
        ax.annotate("", (x + 0.12, y + 0.08), (dx + 0.12, dy), arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.6, shrinkA=1, shrinkB=1))
    boxes[step] = ax.add_patch(FancyBboxPatch((x, y), 0.24, 0.08, boxstyle="round,pad=0.005", fc=WAIT, ec=GREY, lw=2))
    ax.text(x + 0.12, y + 0.04, step, ha="center", va="center", fontsize=12)
status = ax.text(0.5, 0.395, "", ha="center", fontsize=11.5)
ax.text(0.04, 0.335, "Recall: which language does the user prefer?", fontsize=10.5)
bars = []
for j, (score, text) in enumerate(SCORES):
    y = 0.255 - 0.085 * j
    ax.text(0.04, y + 0.03, text.replace("The user ", "")[:38], fontsize=9.5, va="bottom")
    bars.append((ax.add_patch(Rectangle((0.04, y - 0.01), 0, 0.03, fc=BLUE if j == 0 else GREY)), ax.text(0.04, y + 0.005, "", fontsize=10, va="center")))


def draw(f):
    k = min(f // PER, len(TRACE))
    colour = {}
    for step, attempt, st in TRACE[:k]:
        colour[step] = {"ok": GREEN, "fail": RED, "skipped": GREY}[st]
    for step, b in boxes.items():
        b.set_facecolor(colour.get(step, WAIT))
    if k:
        step, attempt, st = TRACE[k - 1]
        status.set_text(f"{step}, try {attempt}: {st}" + ("   retrying..." if st == "fail" else ""))
        status.set_color(RED if st == "fail" else "#222222")
    u = min(max((f - 4) / 40, 0.0), 1.0)
    for j, ((bar, txt), (score, _)) in enumerate(zip(bars, SCORES)):
        bar.set_width(0.62 * score * u)
        txt.set_position((0.04 + 0.62 * score * u + 0.015, bar.get_y() + 0.015))
        txt.set_text(f"{score * u:.2f}")
    return []


anim = FuncAnimation(fig, draw, frames=FRAMES, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
