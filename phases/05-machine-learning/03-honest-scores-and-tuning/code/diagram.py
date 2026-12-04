# 레슨 05/03 도해: 데이터를 개발 몫과 봉인한 시험 몫으로 나누는 구조, 그리고 차수를 고르는 반복 순서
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


def split_plan():
    x, y = m.make_data()
    (xd, _), (xt, _) = m.split(x, y)
    d = Diagram()
    d.title("Who sees which rows")
    a = d.box(f"All {len(x)} rows", 0, 0.5, "gray")
    dev = d.box(f"{len(xd)} development rows\nfit and tune here", 1, 0, "blue")
    t = d.box(f"{len(xt)} test rows\nsealed until the end", 1, 1, "red")
    d.arrow(a, dev)
    d.arrow(a, t)
    d.note("Open the test rows once.", near=t, side="b")
    d.save(OUT / "diagram-split-plan.excalidraw")


def tuning_loop():
    d = Diagram()
    d.title("Choosing a setting honestly")
    a = d.box("Try a degree", 0, 0, "blue", step=1)
    b = d.box("Fit on 4 folds,\nscore the 5th", 1, 0, "yellow", step=2)
    c = d.box("Average the\n5 scores", 2, 0, "purple", step=3)
    e = d.box("Keep the degree\nwith the lowest", 1, 1, "green", step=4)
    d.arrow(a, b)
    d.arrow(b, c)
    d.arrow(c, e)
    d.arrow(e, a, label="repeat per degree")
    d.save(OUT / "diagram-tuning-loop.excalidraw")


if __name__ == "__main__":
    split_plan()
    tuning_loop()
