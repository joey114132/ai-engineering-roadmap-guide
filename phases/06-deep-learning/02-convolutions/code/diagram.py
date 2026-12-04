# 레슨 06/02 도해: 창을 밀며 곱해 더하는 합성곱 한 칸의 계산과 합성곱 신경망의 층 흐름을 그린다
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


def slide():
    out = m.conv2d(m.IMG, m.V)
    d = Diagram(numbered=True)
    d.title("One step of a convolution")
    a = d.box("Window\n3 by 3 pixels", 0, 0, "blue")
    b = d.box("Kernel\n9 shared weights", 1, 0, "purple")
    c = d.box(f"One number\n(left edge: {out[3, 0]:.0f})", 2, 0, "green")
    d.arrow(a, b, label="multiply")
    d.arrow(b, c, label="add up")
    d.note("Then slide one pixel and repeat.", near=b, side="b")
    d.save(OUT / "diagram-slide.excalidraw")


def stack():
    d = Diagram(numbered=True)
    d.title("A small CNN")
    a = d.box("Image", 0, 0, "blue")
    b = d.box("Convolution\nfinds edges", 1, 0, "purple")
    c = d.box("Pooling\nkeeps the max", 2, 0, "purple")
    e = d.box("Classifier\nnames the image", 2, 1, "green")
    d.arrow(a, b)
    d.arrow(b, c)
    d.arrow(c, e)
    d.note(f"The kernel has {m.V.size} weights, not {m.dense_weights(8, 3)}.", near=b, side="b")
    d.save(OUT / "diagram-cnn-stack.excalidraw")


if __name__ == "__main__":
    slide()
    stack()
