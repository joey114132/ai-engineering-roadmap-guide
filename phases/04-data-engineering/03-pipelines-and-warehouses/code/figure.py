# 레슨 04/03 그림: 단계마다 남는 행 수와 웨어하우스 질의 결과(사용자별 지출)를 막대로 그린다
import importlib.util
import pathlib
import sqlite3

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "#555555"


def main():
    con = sqlite3.connect(":memory:")
    r = m.run_pipeline(con, m.RAW_CSV, "b1")
    users = m.spend_by_user(con)
    stages = [("raw rows", r["raw"]), ("accepted", r["raw"] - r["rejected"]), ("daily rows", r["daily"]), ("users", len(users))]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5.4))
    ax1.barh([s for s, _ in stages][::-1], [v for _, v in stages][::-1], color=[ORANGE, BLUE, BLUE, BLUE])
    for i, (_, v) in enumerate(stages[::-1]):
        ax1.text(v + 0.1, i, str(v), va="center", fontsize=14)
    ax1.set_xlim(0, 7.5)
    ax1.set_xlabel("rows in the table")
    ax1.set_title("Each step keeps fewer, bigger rows")
    ax2.bar([u for u, _ in users], [t for _, t in users], color=BLUE, width=0.55)
    for i, (_, t) in enumerate(users):
        ax2.text(i, t + 0.4, f"{t:g}", ha="center", fontsize=14)
    ax2.set_ylim(0, 23)
    ax2.set_ylabel("total spend (money units)")
    ax2.set_title("One join answers: spend per user")
    ax2.axhline(0, color=GREY, lw=1)
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-rows-and-spend.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
