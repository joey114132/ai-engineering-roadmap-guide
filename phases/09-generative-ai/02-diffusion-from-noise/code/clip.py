# 레슨 09/02 클립: 두 점에 있던 입자가 노이즈로 흩어지고, 같은 입자들이 노이즈 빼기 60번으로 다시 두 점으로 모인다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FFMpegWriter, FuncAnimation, PillowWriter

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

FPS, FWD, MID, REV, END = 12, 24, 4, 40, 4
N = 300
BLUE, ORANGE = "#0072B2", "#D55E00"
rng = np.random.default_rng(0)
data, eps, ys = m.make_data(N, 1), rng.normal(size=N), rng.uniform(-1, 1, N)
path = m.sample(N, seed=2)
# reverse sampling starts from its own noise, so make the forward run end on that same noise
forward_end = path[0]
fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.1, 0.12, 0.95, 0.74)
head = fig.text(0.5, 0.92, "", ha="center", fontsize=16)
sub = fig.text(0.5, 0.84, "", ha="center", fontsize=12.5, color="#555555")


def draw(frame):
    if frame < FWD:
        t = round(frame * (m.T - 1) / (FWD - 1))
        x = m.q_sample(data, t, forward_end) if t else data
        head.set_text("adding noise")
        sub.set_text(f"step {t + 1} of {m.T}, signal kept {np.sqrt(m.ALPHA_BARS[t]):.2f}")
        color = ORANGE
    elif frame < FWD + MID:
        x, color = m.q_sample(data, m.T - 1, forward_end), ORANGE
        head.set_text("almost pure noise")
        sub.set_text(f"signal kept {np.sqrt(m.ALPHA_BARS[-1]):.2f}")
    else:
        r = min(round((frame - FWD - MID) * m.T / (REV - 1)), m.T)
        x, color = path[r], BLUE
        head.set_text("removing noise")
        sub.set_text(f"{r} of {m.T} denoising steps, mean |x| = {np.abs(x).mean():.2f}")
    ax.clear()
    ax.scatter(x, ys, s=9, color=color, alpha=0.7)
    ax.axvline(-m.MODE, color="#999999", ls=":", lw=1.2)
    ax.axvline(m.MODE, color="#999999", ls=":", lw=1.2)
    ax.set_xlim(-4.5, 4.5)
    ax.set_ylim(-1.3, 1.3)
    ax.set_yticks([])
    ax.set_xlabel("value (dotted lines: the two data points)", fontsize=11)
    return []


anim = FuncAnimation(fig, draw, frames=FWD + MID + REV + END, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
