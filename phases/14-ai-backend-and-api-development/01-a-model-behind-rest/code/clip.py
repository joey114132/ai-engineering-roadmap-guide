# 레슨 14/01 클립: 시험 요청이 하나씩 들어가 API 에서 상태 코드를 받고 성공과 오류 개수가 늘어난다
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

FPS, PER, HOLD = 12, 7, 14
GREEN, ORANGE = "#009E73", "#D55E00"
api = m.Api()
ROWS = [(f"{meth} {path}", *api.handle(meth, path, body)) for meth, path, body in m.DEMO]  # (request, status, body)
N = len(ROWS)

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.02, 0.02, 0.98, 0.98)
ax.set_xlim(0, 10)
ax.set_ylim(-1.7, N + 0.6)
ax.invert_yaxis()
ax.axis("off")
ax.text(0.2, -0.45, "request", fontsize=11, color="#777777")
ax.text(7.0, -0.45, "status", fontsize=11, color="#777777")
req = [ax.text(0.2, i + 0.5, "", fontsize=11.5, va="center") for i in range(N)]
st = [ax.text(7.0, i + 0.5, "", fontsize=13, va="center", fontweight="bold") for i in range(N)]
note = [ax.text(8.1, i + 0.5, "", fontsize=9.5, va="center", color="#555555") for i in range(N)]
tally = ax.text(0.2, N + 0.3, "", fontsize=13)


def draw(frame):
    shown = min(frame // PER + 1, N)
    for i in range(N):
        on = i < shown and (frame >= i * PER + 2)
        req[i].set_text(ROWS[i][0] if i < shown else "")
        st[i].set_text(str(ROWS[i][1]) if on else "")
        st[i].set_color(GREEN if ROWS[i][1] < 300 else ORANGE)
        note[i].set_text(("ok" if ROWS[i][1] < 300 else "fix") if on else "")
    done = [r for i, r in enumerate(ROWS) if i < shown and frame >= i * PER + 2]
    tally.set_text(f"worked: {sum(r[1] < 300 for r in done)}    caller must fix: {sum(r[1] >= 400 for r in done)}")
    return []


anim = FuncAnimation(fig, draw, frames=N * PER + HOLD, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
