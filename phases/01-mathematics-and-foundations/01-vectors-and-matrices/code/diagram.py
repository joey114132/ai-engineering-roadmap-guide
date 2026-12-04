# 레슨 01/01 도해: 한 층이 행렬로 벡터를 옮기는 흐름과 화살표 종류별 결과를 Excalidraw 로 그린다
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
A = m.A


def flow():
    d = Diagram(numbered=True)
    d.title("What one layer does")
    x = d.box("Input vector\n(1, 0)", 0, 0, "blue")
    w = d.box("Matrix A\nthe layer's rule", 1, 0, "purple")
    y = d.box(f"Output vector\n{tuple(m.matvec(A, [1.0, 0.0]))}", 2, 0, "green")
    d.arrow(x, w, label="goes in")
    d.arrow(w, y, label="moves it")
    d.note("Same rule for every input.", near=w, side="b")
    d.save(OUT / "diagram-layer-flow.excalidraw")


def cases():
    (lam1, v1), (lam2, v2) = m.eig2(A)
    d = Diagram()
    d.title("Which arrows keep their line?")
    s = d.box("Pick an arrow,\napply A", 0, 1, "gray")
    a = d.box(f"Along the pull\nlength x{lam1:.0f}, same line", 1, 0, "green")
    b = d.box(f"Other diagonal\nlength x{lam2:.0f}, same line", 1, 1, "yellow")
    c = d.box("Any other arrow\ntilted off its line", 1, 2, "red")
    for t in (a, b, c):
        d.arrow(s, t)
    d.note("Eigenvectors are the green and yellow ones.", near=s, side="b")
    d.save(OUT / "diagram-eigen-cases.excalidraw")


if __name__ == "__main__":
    flow()
    cases()
    # the engine reports labels or notes that found no clear spot in d.warnings; run scripts/build_figures.py and look at the PNGs
