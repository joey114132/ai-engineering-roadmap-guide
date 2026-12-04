# 레슨 06/04 도해: autograd 가 계산 그래프를 기록하고 거꾸로 기울기를 돌려주는 흐름과 GPU 가 병렬로 푸는 행렬 곱을 그린다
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


def record():
    w, x, b = m.Value(0.8), m.Value(2.0), m.Value(-1.0)
    out = m.neuron(w, x, b)
    out.backward()
    d = Diagram(numbered=True)
    d.title("Autograd in two passes")
    a = d.box("Inputs\nw 0.8, x 2, b -1", 0, 0, "blue")
    g = d.box("Record every step\nas a graph", 1, 0, "purple")
    o = d.box(f"Output\n{out.data:.3f}", 2, 0, "green")
    r = d.box(f"Gradients\ndw {w.grad:.2f}\ndx {x.grad:.2f}, db {b.grad:.2f}", 2, 1, "yellow")
    d.arrow(a, g, label="forward")
    d.arrow(g, o)
    d.arrow(o, r, label="walk back")
    d.note("You never write the backward pass.", near=g, side="b")
    d.save(OUT / "diagram-autograd.excalidraw")


def parallel():
    n = 64
    d = Diagram(numbered=True)
    d.title("Why a GPU fits")
    a = d.box("One matmul\n64 by 64", 0, 0, "blue")
    b = d.box(f"{m.independent_dots(n, n)} dot products\nnone wait for another", 1, 0, "purple")
    c = d.box("Thousands of lanes\nrun them together", 2, 0, "green")
    d.arrow(a, b, label="splits into")
    d.arrow(b, c)
    d.note(f"{m.flops(n)} operations in all.", near=b, side="b")
    d.save(OUT / "diagram-gpu-parallel.excalidraw")


if __name__ == "__main__":
    record()
    parallel()
