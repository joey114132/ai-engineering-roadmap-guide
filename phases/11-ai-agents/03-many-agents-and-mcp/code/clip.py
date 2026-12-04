# 레슨 11/03 클립: 작성자와 검토자가 라운드를 돌 때 남은 문제 수가 줄어 합의에 닿는 쪽과 세 라운드 제한에 걸려 멈추는 쪽을 나란히 보인다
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

RUNS = [("Scripted writer", m.refine(m.TASK, m.scripted_writer)), ("Stubborn writer", m.refine(m.TASK, m.stubborn_writer))]
PER, FPS = 18, 10
FRAMES = PER * 3 + 12
GREEN, RED, GREY, BLUE = "#009E73", "#D55E00", "#bbbbbb", "#0072B2"

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.02, 0.02, 0.98, 0.98)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")
ax.text(0.5, 0.955, "Writer and critic, 3 rounds at most", ha="center", fontsize=12.5)
rnd = ax.text(0.5, 0.9, "", ha="center", fontsize=11.5, color="#444444")
panels = []
for k, (name, run) in enumerate(RUNS):
    y0 = 0.46 if k == 0 else 0.0
    ax.add_patch(Rectangle((0.03, y0 + 0.03), 0.94, 0.4, fc="none", ec=GREY, lw=1.5))
    ax.text(0.06, y0 + 0.395, name, fontsize=11.5, weight="bold", va="center")
    draft = ax.text(0.06, y0 + 0.31, "", fontsize=9.5, va="center", color="#222222")
    prob = ax.text(0.06, y0 + 0.235, "", fontsize=10, va="center", color=RED)
    bars = [ax.add_patch(Rectangle((0.06 + i * 0.3, y0 + 0.07), 0, 0.07, fc=GREY)) for i in range(3)]
    labels = [ax.text(0.06 + i * 0.3, y0 + 0.17, f"round {i + 1}", fontsize=9.5, color="#444444") for i in range(3)]
    verdict = ax.text(0.94, y0 + 0.395, "", ha="right", fontsize=11, weight="bold", va="center")
    panels.append((run, draft, prob, bars, verdict))


def draw(f):
    r = min(f // PER, 2)
    local = f - r * PER if f < PER * 3 else PER
    rnd.set_text(f"round {r + 1}")
    for run, draft, prob, bars, verdict in panels:
        hist = run["history"]
        shown = min(r, len(hist) - 1)
        h = hist[shown]
        if r > len(hist) - 1 and not run["accepted"]:
            shown = len(hist) - 1
        draft.set_text(h["draft"][:52] + ("..." if len(h["draft"]) > 52 else "") if local >= 3 else "")
        prob.set_text((f"{len(h['problems'])} problems" if h["problems"] else "no problems") if local >= 8 else "")
        prob.set_color(RED if h["problems"] else GREEN)
        for i, b in enumerate(bars):
            if i < len(hist) and (i < shown or (i == shown and local >= 8)):
                b.set_width(0.26 * len(hist[i]["problems"]) / 2 if hist[i]["problems"] else 0.01)
                b.set_facecolor(RED if hist[i]["problems"] else GREEN)
            else:
                b.set_width(0)
        done = shown == len(hist) - 1 and local >= 12
        verdict.set_text(("accepted" if run["accepted"] else "stopped at the cap") if done else "")
        verdict.set_color(GREEN if run["accepted"] else RED)
    return []


anim = FuncAnimation(fig, draw, frames=FRAMES, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
