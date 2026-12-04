# 레슨 06/01 도해: 신경망 한 번의 순전파와 역전파 흐름, 은닉층이 있어야 XOR 이 풀리는 이유를 그린다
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


def flow():
    d = Diagram(numbered=True)
    d.title("One training step")
    x = d.box("Input\n(1, 0)", 0, 0, "blue")
    h = d.box("Hidden layer\nbends it", 1, 0, "purple")
    o = d.box("Output\na guess", 2, 0, "green")
    ls = d.box("Loss\nhow wrong", 2, 1, "red")
    d.arrow(x, h, label="forward")
    d.arrow(h, o)
    d.arrow(o, ls)
    d.arrow(ls, h, label="blame back")
    d.note("Each dial turns a little to cut the loss.", near=h, side="b")
    d.save(OUT / "diagram-train-step.excalidraw")


def why_hidden():
    p, _ = m.train(m.init(), m.X, m.Y)
    d = Diagram()
    d.title("Why XOR needs a hidden layer")
    a = d.box("One straight line\nat most 3 of 4 right", 0, 0, "red")
    b = d.box("Hidden layer\nbends the space", 1, 0, "purple")
    c = d.box(f"Then one line works\n{m.accuracy(p, m.X, m.Y)} of 4 right", 2, 0, "green")
    d.arrow(a, b, label="add")
    d.arrow(b, c)
    d.note("The hidden layer is what lets a network learn bends.", near=b, side="b")
    d.save(OUT / "diagram-why-hidden.excalidraw")


if __name__ == "__main__":
    flow()
    why_hidden()
