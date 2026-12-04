# 레슨 18/05 그림: 질문 다섯 개에서 정직한 작성기와 욕심 많은 작성기의 보고서 문장이 검증기를 통과한 수와 걸린 수를 쌓은 막대 PNG 한 장으로 그린다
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
    ok, flagged = [], []
    for q, _ in m.QUESTIONS:
        r = m.run_agent(q)
        lines = m.write_report(r["notes"], greedy=True).splitlines()  # a writer that invents when it should say not found
        bad = len(m.verify("\n".join(lines), r["notes"]))
        flagged.append(bad)
        ok.append(len(lines) - bad)
    names = [f"Q{i + 1}" for i in range(len(ok))]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    b1 = ax.bar(names, ok, color=BLUE, label="passes the verifier")
    b2 = ax.bar(names, flagged, bottom=ok, color=ORANGE, label="flagged as unsupported")
    ax.bar_label(b1, labels=[str(v) if v else "" for v in ok], label_type="center", color="white", fontsize=14)
    ax.bar_label(b2, labels=[str(v) if v else "" for v in flagged], label_type="center", color="white", fontsize=14)
    ax.set_ylim(0, 2.4)
    ax.set_yticks([0, 1, 2])
    ax.set_ylabel("report lines")
    ax.set_title("Q5 has no source, so the invented line is flagged", color=GREY)
    ax.legend(loc="upper left")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-verifier-flags.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out, ok, flagged)


if __name__ == "__main__":
    main()
