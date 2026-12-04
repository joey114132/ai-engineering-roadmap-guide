# 레슨 11/02 그림: 기억 점수를 관련도와 최신도로 나눠 쌓은 막대와, 계획 실행 기록을 세 가지 상황에서 보여 준다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)
Q = "which language does the user prefer for scripts"
GREEN, BLUE, RED, GREY = "#009E73", "#0072B2", "#D55E00", "#999999"


def main():
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4), gridspec_kw={"width_ratios": [1.1, 1]})
    q = m.words(Q)
    rows = sorted(((len(q & m.words(t)) / len(q), 0.3 * 0.5 ** ((4 - age) / 4.0), t) for t, age in m.FACTS), reverse=True)
    rows = [r for r in rows if r[0]]
    ys = range(len(rows))[::-1]
    a.barh(list(ys), [r[0] for r in rows], color=BLUE, label="shared words")
    a.barh(list(ys), [r[1] for r in rows], left=[r[0] for r in rows], color=GREEN, label="recent bonus")
    a.set_yticks(list(ys), [r[2].replace("The user ", "")[:40] for r in rows], fontsize=9)
    a.set_title("Score of each fact", fontsize=12)
    a.legend(fontsize=9, loc="lower right")
    cases = [("no failure", 0), ("fails once", 1), ("keeps failing", 9)]
    for i, (label, fail) in enumerate(cases):
        y = 2 - i
        b.text(-0.2, y + 0.42, label, fontsize=10.5, va="bottom")
        for j, (step, attempt, st) in enumerate(m.run_plan(m.PLAN, m.actions(fail_train=fail))):
            col = {"ok": GREEN, "fail": RED, "skipped": GREY}[st]
            b.add_patch(plt.Rectangle((j * 0.9, y - 0.3), 0.82, 0.62, fc=col))
            b.text(j * 0.9 + 0.41, y, step, ha="center", va="center", color="white", fontsize=8.5)
    b.set_xlim(-0.2, 6.4)
    b.set_ylim(-0.6, 2.9)
    b.axis("off")
    b.set_title("Plan runs: green ok, red failed, grey skipped", fontsize=11)
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-recall-and-plan.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
