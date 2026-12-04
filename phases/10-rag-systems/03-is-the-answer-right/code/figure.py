# 레슨 10/03 그림: 질문마다 정답 문서의 순위와, 답변에 근거 없는 문장을 붙였을 때 충실도가 반으로 떨어지는 것을 그린다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def main():
    ev = m.evaluate()
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw={"width_ratios": [1.5, 1]})
    names = [x[2].replace(" ", "\n") for x in m.QA]
    a1.bar(names, ev["ranks"], color=["#009E73" if r == 1 else "#0072B2" if r <= 3 else "#D55E00" for r in ev["ranks"]])
    for i, r in enumerate(ev["ranks"]):
        a1.text(i, r + 0.15, str(r), ha="center", fontsize=12)
    a1.set_ylabel("rank of the gold passage")
    a1.set_title("Retrieval: where the right passage landed")
    a1.axhline(3.5, color="#555555", ls="--", lw=1.2)
    a1.text(-0.4, 3.7, "outside the top 3", ha="left", fontsize=10)
    a2.bar(["copies top\npassage", "adds one\ninvented line"], [ev["faith_grounded"], ev["faith_chatty"]], color=["#009E73", "#D55E00"])
    for i, v in enumerate((ev["faith_grounded"], ev["faith_chatty"])):
        a2.text(i, v + 0.02, f"{v:.2f}", ha="center", fontsize=12)
    a2.set_ylim(0, 1.15)
    a2.set_title("Answer: faithfulness score")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-retrieval-and-faithfulness.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
