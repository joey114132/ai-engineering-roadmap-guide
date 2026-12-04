# 레슨 02/02 클립: 리뷰 열세 개가 label 표로 찾아가 레이블별 더미에 쌓이며 GROUP BY 의 개수와 평균이 자라고 짝 없는 행이 탈락한다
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

FPS, HOLD, PER = 12, 8, 3  # each review takes 3 frames to fly to its pile
COLORS = {1: "#009E73", 2: "#D55E00", 3: "#0072B2"}
BINX = {1: 4.2, 2: 6.0, 3: 7.8, 9: 9.5}  # label 9 does not exist: that pile is the "no match" one
NAME = {r["label_id"]: r["name"] for r in m.LABELS}
S = m.SAMPLES
N = len(S)
START = [(1.0, 9.3 - 0.62 * i) for i in range(N)]

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.02, 0.02, 0.98, 0.9)
ax.set_xlim(0, 10.4)
ax.set_ylim(0, 10)
ax.axis("off")
fig.text(0.5, 0.94, "JOIN, then GROUP BY name", ha="center", fontsize=14)
dots = ax.scatter(*zip(*START), s=170, c=[COLORS.get(s["label_id"], "#999999") for s in S], edgecolors="white", zorder=3)
ax.text(1.0, 9.9, "reviews", ha="center", fontsize=12)
heads = {k: ax.text(x, 3.3, "", ha="center", va="top", fontsize=11) for k, x in BINX.items()}


def target(i, stack):
    return BINX[S[i]["label_id"]] if S[i]["label_id"] in BINX else BINX[9], 3.8 + 0.5 * stack


def draw(frame):
    k = frame - HOLD
    done = min(max(k // PER, 0), N)
    t = (k % PER + 1) / PER if 0 <= k < N * PER else 0
    pos, stacks = [], {}
    for i in range(N):
        key = S[i]["label_id"]
        stacks[key] = stacks.get(key, -1) + 1
        tx, ty = target(i, stacks[key])
        if i < done:
            pos.append((tx, ty))
        elif i == done and t:
            pos.append((START[i][0] + (tx - START[i][0]) * t, START[i][1] + (ty - START[i][1]) * t))
        else:
            pos.append(START[i])
    dots.set_offsets(pos)
    got = m.join(S[:done], m.LABELS, "label_id")
    stats = m.group_stats(got, "name", "words")
    for key, h in heads.items():
        if key == 9:
            h.set_text(f"no match\ndropped: {sum(s['label_id'] == 9 for s in S[:done])}")
        else:
            n, avg = stats.get(NAME[key], (0, None))
            h.set_text(f"{NAME[key]}\nn={n}" + (f"\navg {avg:.1f}" if avg is not None else ""))
    return []


anim = FuncAnimation(fig, draw, frames=HOLD + N * PER + 12, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size)
