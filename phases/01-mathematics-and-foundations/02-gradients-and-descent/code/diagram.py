# 레슨 01/02 도해: 경사 하강법의 반복 고리와 학습률 크기별 결과를 Excalidraw 로 그린다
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


def loop():
    d = Diagram(numbered=True)
    d.title("One round of going downhill")
    a = d.box("Measure the slope\nat where you stand", 0, 0, "blue")
    b = d.box("Step against it,\nlr times as far", 1, 0, "purple")
    c = d.box("Loss usually\ndrops, repeat", 2, 0, "green")
    d.arrow(a, b, label="slope")
    d.arrow(b, c, label="new spot")
    d.note("The slope is the only thing the loop needs.", near=b, side="b")
    d.save(OUT / "diagram-descent-loop.excalidraw")


def rates():
    d = Diagram()
    d.title("Three step sizes, one valley")
    s = d.box(f"Pick lr\nlimit is {m.lr_limit():g}", 0, 1, "gray")
    a = d.box(f"lr 0.01\n{m.steps_to(0.01)} steps to arrive", 1, 0, "yellow")
    b = d.box(f"lr 0.1\n{m.steps_to(0.1)} steps to arrive", 1, 1, "green")
    c = d.box("lr 0.3\nnever arrives", 1, 2, "red")
    for t in (a, b, c):
        d.arrow(s, t)
    d.note("Too small crawls. Too big overshoots farther each time.", near=s, side="b")
    d.save(OUT / "diagram-step-sizes.excalidraw")


if __name__ == "__main__":
    loop()
    rates()
