# 레슨 16/03 클립: 하루 24 시간 동안 요청량 곡선을 따라 피크 고정 용량과 자동 확장 용량이 움직이고 놓친 요청이 쌓이는 모습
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

FPS, HOLD, SUB = 8, 10, 2
d = m.demand()
auto = m.autoscale(d)["counts"]
peak = m.need(max(d))
BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "#555555"
hrs = list(range(24))

fig, ax = plt.subplots(figsize=(4.8, 4.4), dpi=100)
fig.subplots_adjust(0.16, 0.14, 0.96, 0.72)
ax.set_xlim(-0.5, 23.5)
ax.set_ylim(0, 720)
ax.set_xlabel("hour of the day", fontsize=11)
ax.set_ylabel("requests per second", fontsize=11)
ax.spines[["top", "right"]].set_visible(False)
ax.axhline(peak * m.CAP, color=ORANGE, lw=1.8, ls="--", label="fixed at peak")
(cap,) = ax.step([], [], where="mid", color=BLUE, lw=2.4, label="autoscale")
(dem,) = ax.plot([], [], color="#222222", lw=2.4, label="demand")
ax.legend(frameon=False, fontsize=9, loc="upper left")
fig.text(0.5, 0.92, "capacity follows demand, one hour late", ha="center", fontsize=12)
info = fig.text(0.5, 0.80, "", ha="center", fontsize=10.5)
fill = None


def draw(frame):
    global fill
    h = min(frame // SUB, 23)
    dem.set_data(hrs[: h + 1], d[: h + 1])
    cap.set_data(hrs[: h + 1], [n * m.CAP for n in auto[: h + 1]])
    if fill:
        fill.remove()
    fill = ax.fill_between(hrs[: h + 1], d[: h + 1], [n * m.CAP for n in auto[: h + 1]],
                           where=[x > n * m.CAP for x, n in zip(d[: h + 1], auto[: h + 1])], step="mid", color=ORANGE, alpha=0.45)
    done = d[: h + 1]
    cost = sum(auto[: h + 1])
    miss = sum(max(0, x - n * m.CAP) for x, n in zip(done, auto))
    info.set_text(f"hour {h}: {cost} instance-hours, peak sizing {peak * (h + 1)}\nmissed so far: {miss} req/s-hours")
    return []


anim = FuncAnimation(fig, draw, frames=24 * SUB + HOLD, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
