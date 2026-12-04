# 레슨 03/01 도해: 길이 2 인 평균 행이 여섯 행으로 늘어나 빼지는 흐름과 모양 맞춤 규칙의 판정을 Excalidraw 로 그린다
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


def stretch():
    d = Diagram(numbered=True)
    d.title("One row of means, used on every row")
    a = d.box(f"Data\nshape {m.X.shape}", 0, 0, "blue", step=1)
    b = d.box(f"Column means\nshape {m.X.mean(axis=0).shape}", 0, 1, "yellow", step=2)
    c = d.box(f"Stretched down\n{m.X.shape[0]} rows, no copy", 1, 1, "purple", step=3)
    e = d.box(f"Result\nshape {m.standardize(m.X).shape}", 2, 0, "green", step=4)
    d.arrow(b, c)
    d.arrow(a, e, label="minus")
    d.arrow(c, e)
    d.note("NumPy does the stretching itself.", near=c, side="b")
    d.save(OUT / "diagram-stretch-mean.excalidraw")


def rule():
    d = Diagram(numbered=True)
    d.title("Can two shapes broadcast?")
    a = d.box("Line the shapes up\nfrom the right", 0, 0, "gray", step=1)
    b = d.box("Each pair of sizes:\nequal or 1?", 1, 0, "purple", step=2)
    c = d.box("Yes: the 1 is\nstretched to fit", 2, 0, "green", step=3)
    e = d.box("No: shape error,\ne.g. (3,) with (4,)", 1, 1, "red", step=4)
    d.arrow(a, b)
    d.arrow(b, c, label="yes")
    d.arrow(b, e, label="no")
    d.note("(6, 2) with (2,) works. (6, 2) with (6,) fails.", near=e, side="b")
    d.save(OUT / "diagram-broadcast-rule.excalidraw")


if __name__ == "__main__":
    stretch()
    rule()
