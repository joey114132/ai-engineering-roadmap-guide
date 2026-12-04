# 레슨 12/01 클립: 그래프가 draft, check, revise 를 오가며 답의 문장을 하나씩 채운다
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

FPS, PER, HOLD = 12, 12, 12
BLUE, GREEN, GREY, YEL = "#0072B2", "#009E73", "#999999", "#F0E442"
Q = {"question": "how does a vector index find chunks for a query"}
_, trace = m.run_graph(m.make_nodes(m.SENTS), m.EDGES, Q, "draft")
POS = {"draft": (-2.4, 1.0), "check": (0.0, 1.0), "revise": (0.0, -1.0), "END": (2.4, 1.0)}
EDGE = [("draft", "check"), ("check", "revise"), ("revise", "check"), ("check", "END")]

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.02, 0.02, 0.98, 0.98)
ax.set_xlim(-3.6, 3.6)
ax.set_ylim(-3.9, 2.6)
ax.axis("off")
for a, b in EDGE:
    (x0, y0), (x1, y1) = POS[a], POS[b]
    off = 0.2 if (a, b) == ("revise", "check") else -0.2 if (a, b) == ("check", "revise") else 0
    ox = off if x0 == x1 else 0
    ax.annotate("", xy=(x1 + ox, y1), xytext=(x0 + ox, y0), arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.6, shrinkA=26, shrinkB=26))
dots = {n: ax.scatter(*POS[n], s=2400, color="#e8e8e8", ec=GREY, zorder=3) for n in POS}
for n, (x, y) in POS.items():
    ax.text(x, y, "done" if n == "END" else n, ha="center", va="center", fontsize=13, zorder=4)
head = ax.text(0, 2.25, "", ha="center", fontsize=14, color=BLUE)
ans = ax.text(-3.4, -1.9, "", ha="left", va="top", fontsize=10.5, linespacing=1.6)
cov = ax.text(0, -3.6, "", ha="center", fontsize=14, color=GREEN)


def draw(frame):
    n = len(trace)
    v = min(frame // PER, n - 1)
    finished = frame >= PER * n
    for node, d in dots.items():
        d.set_facecolor("#e8e8e8")
    dots["END" if finished else trace[v][0]].set_facecolor(GREEN if finished else YEL)
    shown = v if finished or frame % PER >= PER // 2 else v - 1  # a node's result appears halfway through its turn
    answer = trace[shown][1]["answer"] if shown >= 0 else []
    head.set_text("passed" if finished else f"step {v + 1} of {n}: {trace[v][0]}")
    ans.set_text("answer so far\n" + "\n".join(f"{k}. {s}" for k, s in enumerate(answer, 1)))
    cov.set_text(f"keys covered: {m.covered(answer)} of {len(m.KEYS)}")
    return []


anim = FuncAnimation(fig, draw, frames=PER * len(trace) + HOLD, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
