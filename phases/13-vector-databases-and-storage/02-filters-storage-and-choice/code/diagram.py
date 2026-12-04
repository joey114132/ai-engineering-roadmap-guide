# 레슨 13/02 도해: 검색과 필터의 순서(사후 대 사전)와, 벡터를 어디에 둘지 고르는 갈림길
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


def order():
    P, T, QS = m.make_world()
    post = m.mean_results(m.post_filter, P, T, QS, 5, 0.25)
    d = Diagram()
    d.title("Filter before or after?")
    a = d.box("Find 5\nnearest", 0, 0, "blue")
    b = d.box("Drop those\nthat fail", 1, 0, "yellow")
    c = d.box(f"About {post:.1f}\nleft of 5", 2, 0, "red")
    e = d.box("Drop failing\npoints first", 0, 1, "yellow")
    f = d.box("Find 5 nearest\namong the rest", 1, 1, "blue")
    g = d.box("5 of 5", 2, 1, "green")
    d.arrow(a, b)
    d.arrow(b, c)
    d.arrow(e, f)
    d.arrow(f, g)
    d.note("A filter that keeps a quarter of the points.", 40, 330)
    d.save(OUT / "diagram-order.excalidraw")


def choice():
    d = Diagram()
    d.title("Where should vectors live?")
    q = d.box("Where do your\nrows live today?", 1, 0, "gray", shape="diamond")
    a = d.box("Already in\nPostgreSQL:\nadd a vector column", 0, 1, "green")
    b = d.box("No servers\nwanted: a managed\nservice", 1, 1, "blue")
    c = d.box("Keyword plus\nvector mix:\nan engine with hybrid", 2, 1, "purple")
    for t in (a, b, c):
        d.arrow(q, t)
    d.save(OUT / "diagram-choice.excalidraw")


if __name__ == "__main__":
    order()
    choice()
