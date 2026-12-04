# 레슨 08/02 그림: 프롬프트별 점수와, 예산이 늘수록 남는 메시지 수와 주문번호가 살아남는 지점
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)
BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "#555555"


def main():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 5), gridspec_kw={"width_ratios": [1, 1.5]})
    names = list(m.PROMPTS)
    a1.bar(names, [m.score(m.PROMPTS[k]) for k in names], color=[ORANGE if k == m.best_prompt() else BLUE for k in names])
    for i, k in enumerate(names):
        a1.text(i, m.score(m.PROMPTS[k]) + 0.05, f"{m.score(m.PROMPTS[k])}/{len(m.CASES)}", ha="center", fontsize=14)
    a1.set_ylim(0, len(m.CASES) + 0.3)
    a1.set_ylabel(f"cases right out of {len(m.CASES)}")
    a1.set_title("Only one wording passes")
    budgets = list(range(10, 100, 3))
    msgs = m.chat()
    kept = [len(m.fit(msgs, b)[0]) for b in budgets]
    a2.step(budgets, kept, where="post", color=BLUE, lw=2.5)
    found = [b for b in budgets if m.answer(m.fit(msgs, b)[0]) != "I don't know"]
    a2.axvline(found[0], color=ORANGE, ls="--", lw=2)
    a2.text(found[0] + 1, 3, "order number\nfinally fits", color=ORANGE, fontsize=12)
    a2.set_xlabel("window budget (words)")
    a2.set_ylabel("messages kept")
    a2.set_title("The old fact appears only when the budget is large")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-prompt-scores-and-budget.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out, found[0])


if __name__ == "__main__":
    main()
