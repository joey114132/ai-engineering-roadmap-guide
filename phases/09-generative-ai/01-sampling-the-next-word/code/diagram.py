# 레슨 09/01 도해: 점수에서 낱말 하나가 나오기까지의 경로와, 탐욕이 반복하는 이유를 Excalidraw 로 그린다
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


def pipeline():
    d = Diagram(numbered=True)
    d.title("From scores to one word")
    a = d.box("Scores for\nevery word", 0, 0, "blue", step=1)
    b = d.box("Divide by\ntemperature", 1, 0, "purple", step=2)
    c = d.box("Softmax:\nprobabilities", 2, 0, "purple", step=3)
    e = d.box("Cut the tail:\ntop-k or top-p", 2, 1, "yellow", step=4)
    f = d.box("Draw one\nword", 1, 1, "green", step=5)
    for x, y in ((a, b), (b, c), (c, e), (e, f)):
        d.arrow(x, y)
    d.note("Greedy skips the draw and takes the top word.", near=f, side="b")
    d.save(OUT / "diagram-pipeline.excalidraw")


def loops():
    g, s = m.generate(30, greedy=True), m.generate(30, p=0.9, seed=1)
    d = Diagram()
    d.title("Same odds, two ways to pick")
    a = d.box("Same next-word\nprobabilities", 0, 1, "gray")
    b = d.box(f"Greedy, repeats {m.repeat_rate(g):.0%}\nthe cat the cat the cat", 1, 0, "red")
    c = d.box(f"Top-p, repeats {m.repeat_rate(s):.0%}\n{' '.join(s[:6])}", 1, 2, "green")
    d.arrow(a, b)
    d.arrow(a, c)
    d.note("30 steps each, so 30 word pairs. Repeats = pairs seen before.", near=a, side="b")
    d.save(OUT / "diagram-greedy-vs-sampling.excalidraw")


if __name__ == "__main__":
    pipeline()
    loops()
