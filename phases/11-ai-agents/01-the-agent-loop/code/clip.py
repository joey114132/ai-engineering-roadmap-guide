# 레슨 11/01 클립: 모델이 도구를 부르고 결과를 되받는 루프가 한 바퀴씩 돌며 기록이 쌓이고 마지막에 답이 나온다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FFMpegWriter, FuncAnimation, PillowWriter
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

LOG = []
RES = m.run(m.TASK, m.scripted_model, log=LOG)
PER, FPS = 20, 10
FRAMES = PER * RES["steps"] + 10
BLUE, YELLOW, GREEN, GREY = "#0072B2", "#E69F00", "#009E73", "#bbbbbb"

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.02, 0.02, 0.98, 0.98)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")
ax.text(0.5, 0.95, "The agent loop", ha="center", fontsize=14)
step = ax.text(0.5, 0.89, "", ha="center", fontsize=11.5, color="#444444")
box = {}
for name, x in (("model", 0.04), ("tool", 0.58)):
    box[name] = FancyBboxPatch((x, 0.62), 0.36, 0.17, boxstyle="round,pad=0.01", fc="white", ec=GREY, lw=2.5)
    ax.add_patch(box[name])
    ax.text(x + 0.18, 0.705, name.capitalize(), ha="center", va="center", fontsize=13)
call = ax.add_patch(FancyArrowPatch((0.41, 0.72), (0.57, 0.72), arrowstyle="-|>", mutation_scale=18, color=GREY, lw=2.5))
back = ax.add_patch(FancyArrowPatch((0.57, 0.67), (0.41, 0.67), arrowstyle="-|>", mutation_scale=18, color=GREY, lw=2.5))
lines = [ax.text(0.04, 0.54 - 0.08 * j, "", fontsize=10.5, va="center", family="monospace") for j in range(6)]
limit = ax.text(0.5, 0.035, f"step limit: {6}   steps used: ", ha="center", fontsize=11, color="#444444")


def transcript(upto):
    out = [("user", m.TASK)]
    for k, row in enumerate(LOG[:upto]):
        out += [("model", f"weather({row['args']['city']}, celsius=True)"), ("tool", row["observation"])]
    return out


def draw(f):
    s = min(f // PER, RES["steps"] - 1)
    local = f - s * PER if f < PER * RES["steps"] else PER
    last = s == RES["steps"] - 1
    step.set_text(f"step {s + 1}")
    for b in box.values():
        b.set_edgecolor(GREY)
    call.set_color(GREY)
    back.set_color(GREY)
    shown = transcript(s)
    if local < 6:
        box["model"].set_edgecolor(BLUE)
    elif local < 12 and not last:
        box["model"].set_edgecolor(BLUE)
        call.set_color(BLUE)
        shown += [("model", f"weather({LOG[s]['args']['city']}, celsius=True)")]
    elif not last:
        box["tool"].set_edgecolor(YELLOW)
        back.set_color(YELLOW)
        shown += [("model", f"weather({LOG[s]['args']['city']}, celsius=True)"), ("tool", LOG[s]["observation"])]
    if last and local >= 6:
        box["model"].set_edgecolor(GREEN)
        shown += [("model", "FINAL " + RES["answer"].split(":")[0])]
    for j, t in enumerate(lines):
        role, text = shown[j] if j < len(shown) else ("", "")
        t.set_text(f"{role:>5}: {text}" if role else "")
        t.set_color({"user": "#444444", "model": BLUE, "tool": "#9a6a00"}.get(role, "#000000"))
        if text.startswith("FINAL"):
            t.set_color(GREEN)
    limit.set_text(f"step limit: 6    steps used: {s + 1}")
    return []


anim = FuncAnimation(fig, draw, frames=FRAMES, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
