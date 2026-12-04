# 레슨 18/05 클립: 질문 4 의 에이전트 실행에서 검색, 읽기와 메모, 비공개 주소 거절, 끝, 보고서, 검증 통과가 한 줄씩 차례로 나타난다
import importlib.util
import pathlib
import textwrap

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FFMpegWriter, FuncAnimation, PillowWriter

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

FPS, PER = 12, 24
q = m.QUESTIONS[3][0]
run = m.run_agent(q)
report = m.write_report(run["notes"])
flags = m.verify(report, run["notes"])
rows = []  # (text, color)
for i, (kind, arg, obs) in enumerate(run["trace"], 1):
    short = arg.replace("https://example.org/", "") if kind == "fetch" else "web"
    if kind == "fetch" and obs.startswith("refused"):
        rows.append((f"step {i}: fetch {arg[:28]}...\nrefused: private address", "#D55E00"))
    elif kind == "fetch":
        rows.append((f"step {i}: fetch {short}\nnote: {run['notes'][0][1]}", "#0072B2"))
    else:
        rows.append((f"step {i}: search\n{len(m.search(arg))} pages found", "#555555"))
rows.append((f"step {len(run['trace']) + 1}: done, stop on its own", "#555555"))
rows.append(("report:\n" + "\n".join(textwrap.wrap(report, 46)), "#222222"))
rows.append((f"verifier: {len(flags)} unsupported lines", "#009E73"))

fig, ax = plt.subplots(figsize=(4.8, 3.6), dpi=100)
fig.subplots_adjust(0.04, 0.03, 0.96, 0.97)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")
ax.text(0.5, 0.96, "\n".join(textwrap.wrap(q, 50)), ha="center", va="top", fontsize=9, weight="bold")
ys = [0.84, 0.69, 0.54, 0.43, 0.25, 0.08]
texts = [ax.text(0.03, y, "", va="center", fontsize=8, color=c) for (t, c), y in zip(rows, ys)]


def draw(frame):
    k = frame // PER
    for i, ((t, c), tx) in enumerate(zip(rows, texts)):
        tx.set_text(t if i <= k else "")
    return []


frames = len(rows) * PER + 2 * FPS
anim = FuncAnimation(fig, draw, frames=frames, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size, len(rows))
