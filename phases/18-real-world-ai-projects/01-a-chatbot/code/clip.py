# 레슨 18/01 클립: 메시지 막대가 한 턴씩 쌓이고 모델이 보는 창이 오른쪽으로 밀리며 마지막 답이 단어씩 스트리밍된다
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

FPS, PER, WORD = 12, 12, 5
plain, pinned = m.run_demo(False), m.run_demo(True)
msgs = [t for r in plain for t in (r["user"], r["reply"])]  # user, assistant, user, assistant ...
xs = [0]
for t in msgs:
    xs.append(xs[-1] + len(t))
N = len(plain)
words = list(m.stream(plain[-1]["reply"]))

fig, ax = plt.subplots(figsize=(4.8, 3.6), dpi=100)
fig.subplots_adjust(0.03, 0.03, 0.97, 0.97)
ax.set_xlim(-2, xs[-1] + 2)
ax.set_ylim(-3.4, 2.4)
ax.axis("off")
blocks = [ax.add_patch(Rectangle((xs[i], 0), len(t) - 1, 1, color="#0072B2" if i % 2 == 0 else "#999999", alpha=0)) for i, t in enumerate(msgs)]
win = ax.add_patch(Rectangle((0, -0.15), 1, 1.3, fill=False, ec="#222222", lw=2.4, alpha=0))
head = ax.text(xs[-1] / 2, 1.8, "", ha="center", fontsize=11)
ax.text(xs[-1] / 2, 1.3, "blue: you, gray: bot, box: what the model sees", ha="center", fontsize=8, color="#555555")
user = ax.text(xs[-1] / 2, -0.9, "", ha="center", fontsize=10, color="#0072B2")
bot = ax.text(xs[-1] / 2, -1.7, "", ha="center", fontsize=10, color="#555555")
fix = ax.text(xs[-1] / 2, -2.6, "", ha="center", fontsize=10, color="#009E73")


def draw(frame):
    k = min(frame // PER, N - 1)  # turn index, 0-based
    r = plain[k]
    late = frame >= N * PER  # the last reply streams after the final turn
    reply_in = (frame % PER) >= PER // 2 or late
    head.set_text(f"turn {k + 1} of {N}")
    shown = 2 * k + (2 if reply_in else 1)
    for i, b in enumerate(blocks):
        b.set_alpha(0 if i >= shown else 1.0 if i >= 2 * k + 1 - r["kept"] else 0.3)
    first = 2 * k + 1 - r["kept"]
    win.set_x(xs[first])
    win.set_width(xs[2 * k + 1] - xs[first] - 1)
    win.set_alpha(1)
    user.set_text(f'you: "{r["user"]}"')
    n = min(len(words), (frame - N * PER) // WORD + 1) if late else 0  # words of the last reply shown so far
    bot.set_text("bot: " + ("".join(words[:n]) if late else r["reply"] if reply_in and k < N - 1 else ""))
    fix.set_text(f'with a pinned fact: "{pinned[-1]["reply"]}"' if late and n >= len(words) else "")
    return []


frames = N * PER + len(words) * WORD + 2 * FPS
anim = FuncAnimation(fig, draw, frames=frames, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
