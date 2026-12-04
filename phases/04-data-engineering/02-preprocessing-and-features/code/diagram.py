# 레슨 04/02 도해: 학습 구간에서만 배우는 흐름과 열마다 만드는 특성을 Excalidraw 로 그린다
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


def fit_flow():
    tr, te = m.split(len(m.AGE))
    d = Diagram()
    d.title("Learn on train, reuse on test")
    a = d.box(f"Train rows\n({len(tr)})", 0, 0, "blue")
    f = d.box("Learn median,\nmean, spread", 1, 0, "purple")
    o = d.box("Train matrix", 2, 0, "green")
    b = d.box(f"Test rows\n({len(te)})", 0, 1, "yellow")
    g = d.box("Apply the same\nnumbers", 1, 1, "purple")
    q = d.box("Test matrix", 2, 1, "green")
    d.arrow(a, f)
    d.arrow(f, o, label="transform")
    d.arrow(f, g, label="numbers")
    d.arrow(b, g)
    d.arrow(g, q)
    d.note("Test rows never change the numbers.", near=g, side="b")
    d.save(OUT / "diagram-fit-on-train.excalidraw")


def columns():
    d = Diagram()
    d.title("Raw columns to features")
    a = d.box("Age with gaps", 0, 1, "gray")
    s = d.box("Fill gaps,\nthen scale", 1, 1, "purple")
    z = d.box("age, scaled", 2, 1, "green")
    c = d.box("City with gaps", 0, 0, "gray")
    h = d.box("One column\nper city", 1, 0, "purple")
    o = d.box("3 city columns", 2, 0, "green")
    f = d.box(f"Age {m.FLAG_AT}\nor older?", 1, 2, "purple")
    n = d.box("New age flag", 2, 2, "green")
    for u, v in ((a, s), (s, z), (c, h), (h, o), (a, f), (f, n)):
        d.arrow(u, v)
    d.note("A new column built from an old one.", near=f, side="l")
    d.save(OUT / "diagram-columns-to-features.excalidraw")


if __name__ == "__main__":
    fit_flow()
    columns()
