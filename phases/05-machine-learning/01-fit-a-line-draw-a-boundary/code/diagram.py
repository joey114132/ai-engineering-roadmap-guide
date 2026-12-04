# 레슨 05/01 도해: 숫자 답과 범주 답의 차이, 그리고 추측 보정 측정 반복으로 직선을 맞추는 순환을 그린다
import importlib.util
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "scripts"))
from excal import Diagram  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "assets"
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def two_answers():
    x, y = m.make_line_data()
    w, b, _ = m.fit_line_gd(x, y)[-1]
    d = Diagram()
    d.title("Two kinds of answer")
    a = d.box("Inputs and\ncorrect answers", 0, 0.5, "blue")
    r = d.box("Learned rule", 1, 0.5, "purple")
    n = d.box(f"Regression:\na number, {w * 0.5 + b:.1f}", 2, 0, "green")
    c = d.box("Classification:\na category and\na probability", 2, 1, "green")
    d.arrow(a, r)
    d.arrow(r, n)
    d.arrow(r, c)
    d.save(OUT / "diagram-two-answers.excalidraw")


def descent():
    d = Diagram(numbered=True)
    d.title("Fitting by small steps")
    g = d.box("Guess a line", 0, 0, "blue", step=1)
    e = d.box("Measure the\naverage error", 1, 0, "yellow", step=2)
    s = d.box("Nudge the line\ndownhill", 2, 0, "purple", step=3)
    k = d.box("Beats the\nbaseline?", 1, 1, "red", shape="diamond", step=4)
    d.arrow(g, e)
    d.arrow(e, s)
    d.arrow(s, g, label="repeat")
    d.arrow(e, k)
    d.note("Baseline: always say the mean.", near=k, side="b")
    d.save(OUT / "diagram-fit-by-steps.excalidraw")


if __name__ == "__main__":
    two_answers()
    descent()
