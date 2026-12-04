# 레슨 15/03 클립: 후보 세 개가 차례로 골든 세트에서 점수를 받고 기준선과 비교되어 PASS 또는 BLOCKED 도장을 받는 모습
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

FPS, GROW, HOLD = 12, 12, 12  # per candidate: 12 frames of bars growing, 12 frames of verdict
BLUE, GREEN, RED, GREY = "#0072B2", "#009E73", "#D55E00", "#999999"
rows = m.make_rows()
base = m.scores(m.BASELINE, rows)
names = list(m.CANDIDATES)
sc = [m.scores(m.CANDIDATES[n], rows) for n in names]
fails = [m.gate(m.BASELINE, m.CANDIDATES[n], rows) for n in names]
groups = ["overall", *m.SLICES]
TOL = {"overall": 0.01, "common": 0.03, "rare": 0.03}

fig, ax = plt.subplots(figsize=(4.8, 4.4), dpi=100)
fig.subplots_adjust(0.15, 0.12, 0.96, 0.8)
ax.set_ylim(0.5, 0.95)
ax.set_xlim(-0.6, 2.6)
ax.set_xticks(range(3), groups, fontsize=12)
ax.set_ylabel("accuracy", fontsize=11)
ax.spines[["top", "right"]].set_visible(False)
for i, g in enumerate(groups):  # the baseline, drawn as a dashed line over each group
    ax.hlines(base[g], i - 0.4, i + 0.4, color=GREY, ls="--", lw=2)
    ax.text(i, base[g] + 0.005, f"{base[g]:.2f}", ha="center", fontsize=10, color=GREY, bbox=dict(fc="white", ec="none", pad=1))
bars = ax.bar(range(3), [0] * 3, 0.5, color=BLUE)
head = fig.text(0.5, 0.92, "", ha="center", fontsize=14)
verdict = fig.text(0.5, 0.84, "", ha="center", fontsize=14, weight="bold")


def draw(frame):
    k, f = divmod(frame, GROW + HOLD)
    k = min(k, len(names) - 1)
    t = min((f + 1) / GROW, 1.0)
    head.set_text(f"candidate: {names[k]}")
    for i, g in enumerate(groups):
        bars[i].set_height(0.5 + (sc[k][g] - 0.5) * t)
        bars[i].set_color(RED if t >= 1 and sc[k][g] < base[g] - TOL[g] else BLUE)
    if t >= 1:
        verdict.set_text("PASS" if not fails[k] else "BLOCKED")
        verdict.set_color(GREEN if not fails[k] else RED)
    else:
        verdict.set_text("")
    return []


anim = FuncAnimation(fig, draw, frames=(GROW + HOLD) * len(names), interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
