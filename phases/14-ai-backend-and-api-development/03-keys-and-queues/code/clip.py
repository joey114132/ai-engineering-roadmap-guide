# 레슨 14/03 클립: 작업자가 3번 작업을 쥔 채 죽으면 메모리 큐는 3~6번을 잃고 데이터베이스 큐는 임대가 끝난 뒤 3번을 다시 해 6개를 모두 끝낸다
import importlib.util
import pathlib
import tempfile

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FFMpegWriter, FuncAnimation, PillowWriter
from matplotlib.patches import FancyBboxPatch

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

N, CRASH, FPS, PER, HOLD = 6, 3, 12, 7, 12
COL = {"queued": "#dddddd", "running": "#F0E442", "done": "#009E73", "lost": "#D55E00"}


def record():
    """Run the real queue and snapshot the database row states after each event."""
    snaps, d = [], tempfile.mkdtemp()
    c = m.open_db(d + "/q.db")
    for i in range(N):
        m.enqueue(c, f"job {i + 1}")

    def snap(label, now, crashed=False):
        rows = {i: s for i, s in c.execute("SELECT id, state FROM jobs")}
        tries = {i: t for i, t in c.execute("SELECT id, tries FROM jobs")}
        mem = {i: ("done" if s == "done" and not (crashed and i >= CRASH) else "lost" if crashed and i >= CRASH else "queued") for i, s in rows.items()}
        snaps.append((label, now, rows, tries, mem))

    now, crashed = 0.0, False
    snap("six jobs wait", now)
    while (job := m.claim(c, now)) is not None:
        if job[0] == CRASH and not crashed:
            snap("worker holds job 3...", now)
            crashed, now = True, now + 10
            c = m.open_db(d + "/q.db")
            snap("...and dies", now, True)
            continue
        m.finish(c, job[0])
        snap("lease ran out: job 3 retried" if job[0] == CRASH else f"job {job[0]} finished", now, crashed)
    return snaps


SNAPS = record()
fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=100)
fig.subplots_adjust(0.02, 0.02, 0.98, 0.98)
ax.set_xlim(0, 7)
ax.set_ylim(0, 8)
ax.axis("off")
title = ax.text(3.5, 7.3, "", ha="center", fontsize=14)
ax.text(0.2, 5.55, "queue in memory", fontsize=12)
ax.text(0.2, 3.35, "queue in a database", fontsize=12)
cells = {}
for row, y in (("mem", 4.4), ("db", 2.2)):
    for i in range(N):
        p = FancyBboxPatch((0.3 + i * 1.0, y), 0.8, 0.8, boxstyle="round,pad=0.02", fc="#dddddd", ec="#555555", lw=1.5)
        ax.add_patch(p)
        ax.text(0.7 + i * 1.0, y + 0.4, str(i + 1), ha="center", va="center", fontsize=13)
        cells[row, i + 1] = p
tries = ax.text(0.3, 1.5, "", fontsize=11, color="#555555")
tally = ax.text(3.5, 0.5, "", ha="center", fontsize=13)


def draw(frame):
    label, now, rows, tr, mem = SNAPS[min(frame // PER, len(SNAPS) - 1)]
    title.set_text(label)
    for i in range(1, N + 1):
        cells["mem", i].set_facecolor(COL[mem[i]])
        cells["db", i].set_facecolor(COL[rows[i]])
    tries.set_text(f"job 3 tries in the database: {tr[CRASH]}" if tr[CRASH] else "")
    tally.set_text(f"finished: memory {sum(v == 'done' for v in mem.values())}   database {sum(v == 'done' for v in rows.values())}")
    return []


anim = FuncAnimation(fig, draw, frames=len(SNAPS) * PER + HOLD, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size, len(SNAPS), "snapshots")
