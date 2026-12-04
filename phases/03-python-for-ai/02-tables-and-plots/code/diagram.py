# 레슨 03/02 도해: 표에서 걸러 묶어 요약하고 그림으로 가는 흐름과 질문에 맞는 그림을 고르는 갈림길을 Excalidraw 로 그린다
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
T = m.read_table(m.CSV)


def flow():
    d = Diagram(numbered=True)
    d.title("From a table to a picture")
    a = d.box(f"Table\n{len(T['run'])} runs, 3 columns", 0, 0, "blue", step=1)
    b = d.box("Group\nby model", 1, 0, "purple", step=2)
    c = d.box("Summary\none mean each", 2, 0, "yellow", step=3)
    e = d.box("Plot\nevery run", 1, 1, "green", step=4)
    d.arrow(a, b)
    d.arrow(b, c)
    d.arrow(b, e, label="values")
    d.note("Both means are 0.80, yet the runs differ.", near=c, side="b")
    d.save(OUT / "diagram-table-to-picture.excalidraw")


def pick():
    d = Diagram(numbered=True)
    d.title("Which picture answers my question?")
    q = d.box("What do I want\nto see?", 1, 0, "gray", step=1)
    a = d.box("How values\nspread: histogram", 0, 1, "blue", step=2)
    b = d.box("Compare groups:\nbars with points", 1, 1, "green", step=3)
    c = d.box("Change over time:\nline", 2, 1, "purple", step=4)
    d.arrow(q, a)
    d.arrow(q, b)
    d.arrow(q, c)
    d.note("A mean alone is not a picture of the data.", near=b, side="b")
    d.save(OUT / "diagram-pick-a-plot.excalidraw")


if __name__ == "__main__":
    flow()
    pick()
