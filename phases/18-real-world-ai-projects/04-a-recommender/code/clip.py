# 레슨 18/04 클립: 한 사용자의 좋아요 격자에서 숨긴 항목을 두고 인기 순위와 아이템 유사도와 SVD 의 상위 10개가 차례로 표시되며 적중 여부가 뜬다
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

FPS, INTRO, PER = 12, 30, 30
train, held = m.split(m.make_likes())
methods = [("popularity", m.popularity), ("item-item", m.item_item), ("plain SVD", m.svd)]
tops = [m.top_k(f(train), train) for _, f in methods]
user = next(u for u in range(len(train)) if held[u] >= 0 and held[u] in tops[1][u] and held[u] not in tops[0][u] and held[u] not in tops[2][u])
h = int(held[user])
R = m.compare()

fig, ax = plt.subplots(figsize=(4.8, 3.6), dpi=100)
fig.subplots_adjust(0.03, 0.03, 0.97, 0.97)
ax.set_xlim(-0.3, 10.3)
ax.set_ylim(-2.6, 7.2)
ax.axis("off")
pos = [(i % 10, 5 - i // 10) for i in range(m.N_ITEMS)]
sq = [ax.add_patch(Rectangle((x + 0.05, y + 0.05), 0.85, 0.85, fc="#eeeeee" if train[user, i] == 0 else "#0072B2", ec="none")) for i, (x, y) in enumerate(pos)]
ring = ax.add_patch(Rectangle((pos[h][0], pos[h][1]), 0.95, 0.95, fill=False, ec="black", lw=2.5, ls="--", alpha=0))
marks = [ax.add_patch(Rectangle((pos[i][0] + 0.2, pos[i][1] + 0.2), 0.55, 0.55, fc="#D55E00", ec="none", alpha=0)) for i in range(m.N_ITEMS)]
title = ax.text(5, 6.6, f"user {user}: blue = liked, dashed box = hidden", ha="center", fontsize=9)
verdict = ax.text(5, -0.7, "", ha="center", fontsize=11)
tally = ax.text(5, -1.8, "", ha="center", fontsize=9, color="#555555")


def draw(frame):
    k = (frame - INTRO) // PER if frame >= INTRO else -1  # which method is on screen
    ring.set_alpha(1 if frame >= 10 else 0)
    for mk in marks:
        mk.set_alpha(0)
    if 0 <= k < len(methods):
        for i in tops[k][user]:
            marks[i].set_alpha(1)
        hit = h in tops[k][user]
        name = methods[k][0]
        shown = (frame - INTRO) % PER > 12
        verdict.set_text(f"{name}: {'HIT' if hit else 'miss'}" if shown else f"{name}: top 10")
        verdict.set_color(("#0072B2" if hit else "#D55E00") if shown else "#222222")
        tally.set_text("")
    elif k >= len(methods):
        verdict.set_text("")
        tally.set_text("hit rate over all users: " + ", ".join(f"{n} {R[key]:.2f}" for n, key in (("pop", "popularity"), ("item", "item_item"), ("svd", "svd"))))
    return []


frames = INTRO + PER * len(methods) + 3 * FPS
anim = FuncAnimation(fig, draw, frames=frames, interval=1000 / FPS, blit=False)
out = HERE.parent / "assets"
out.mkdir(exist_ok=True)
anim.save(out / "clip.gif", writer=PillowWriter(fps=FPS))
anim.save(out / "clip.mp4", writer=FFMpegWriter(fps=FPS, codec="libx264", extra_args=["-pix_fmt", "yuv420p"]))
print(out / "clip.gif", (out / "clip.gif").stat().st_size, "user", user)
