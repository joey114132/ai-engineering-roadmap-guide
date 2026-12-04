# 레슨 04/03 클립: 원본 행의 복사본이 파이프라인을 지나 일별 합계 표로 쌓이고 잘못된 행은 걸러진다
import csv
import importlib.util
import io
import pathlib
import sqlite3

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FFMpegWriter, FuncAnimation, PillowWriter

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

ROWS = list(csv.reader(io.StringIO(m.RAW_CSV)))[1:]
GROUPS = [(u, d) for u, d, _ in m.etl_python(m.RAW_CSV)]  # right-hand table slots, from the pipeline's own result
TOTALS = {(u, d): t for u, d, t in m.etl_python(m.RAW_CSV)}
_con = sqlite3.connect(":memory:")
STATS = m.run_pipeline(_con, m.RAW_CSV, "b1")
_bad = [a for (a,) in _con.execute(f"SELECT amount FROM raw_events WHERE NOT ({m.GOOD})")]  # the SQL's own verdict
BAD = [r[1] in _bad for r in ROWS]
FPS, START, GAP, TRAVEL, TAIL = 12, 6, 7, 16, 16
BLUE, RED, GREEN, GREY = "#0072B2", "#D55E00", "#009E73", "#999999"
ease = lambda u: u * u * (3 - 2 * u)  # noqa: E731
short = lambda d: d[5:]  # noqa: E731
LY = lambda i: 7.9 - i * 1.05  # noqa: E731
RY = lambda j: 7.9 - j * 1.3  # noqa: E731

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.02, 0.02, 0.98, 0.98)
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis("off")
ax.text(0.2, 9.4, "raw_events", fontsize=13, weight="bold")
ax.text(6.0, 9.4, "daily_spend", fontsize=13, weight="bold")
ax.plot([4.5, 4.5], [1.6, 9.0], color="#dddddd", lw=2, ls="--")
ax.text(4.5, 9.4, "SQL", fontsize=12, color=GREY, ha="center")
for i, r in enumerate(ROWS):
    ax.text(0.2, LY(i), f"{r[0]} {r[1]} {short(r[2])}", fontsize=13, va="center", color="black")
slots = [ax.text(6.0, RY(j), f"{u} {short(d)}  0", fontsize=13, va="center", color=GREY) for j, (u, d) in enumerate(GROUPS)]
tokens = [ax.text(0, 0, f"{r[0]} {r[1]}", fontsize=12, va="center", color=BLUE, visible=False, zorder=5) for r in ROWS]
foot = ax.text(5, 0.7, "", ha="center", fontsize=13)


def draw(frame):
    sums = dict.fromkeys(GROUPS, 0.0)
    done = 0
    for i, r in enumerate(ROWS):
        t = (frame - START - i * GAP) / TRAVEL
        tok = tokens[i]
        tok.set_visible(0 < t < 1.6)
        x0, y0 = 3.4, LY(i)
        if BAD[i]:
            u = np.clip(t, 0, 1)
            tok.set_visible(0 < t < 1)
            tok.set_position((x0 + ease(min(u / 0.5, 1)) * (4.3 - x0), y0 - max(0, (u - 0.5) / 0.5) * 2.5))
            tok.set_color(RED if u > 0.4 else BLUE)
            tok.set_alpha(1.0 - max(0.0, (u - 0.6) / 0.4))
            continue
        key = (r[0], r[2])
        j = GROUPS.index(key)
        u = ease(np.clip(t, 0, 1))
        tok.set_position((x0 + u * (6.0 - x0), y0 + u * (RY(j) - y0)))
        tok.set_alpha(1.0 if t < 1 else 0.0)
        if t >= 1:
            sums[key] += float(r[1])
            done += 1
    for j, key in enumerate(GROUPS):
        arrived = sums[key] > 0
        slots[j].set_text(f"{key[0]} {short(key[1])}  {sums[key]:g}")
        slots[j].set_color(GREEN if arrived else GREY)
    foot.set_text(f"raw {STATS['raw']}, rejected {STATS['rejected']}, daily_spend {STATS['daily']}" if frame >= START + 5 * GAP + TRAVEL else "")
    return []


n = START + 5 * GAP + TRAVEL + TAIL
anim = FuncAnimation(fig, draw, frames=n, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
