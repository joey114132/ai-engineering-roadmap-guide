# 레슨 08/01 도해: 다음 토큰을 뽑는 반복 고리와 GPT-2 small 의 파라미터가 있는 곳을 Excalidraw 로 그린다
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
    d.title("One loop writes everything")
    a = d.box("Text so far\nthe cat", 0, 0, "blue", step=1)
    b = d.box("Model gives\neach word a score", 1, 0, "purple", step=2)
    c = d.box("Softmax makes\nprobabilities", 2, 0, "purple", step=3)
    e = d.box("Draw one word\nat random", 2, 1, "green", step=4)
    f = d.box("Append it,\nrepeat", 1, 1, "yellow", step=5)
    d.arrow(a, b)
    d.arrow(b, c)
    d.arrow(c, e, label="temperature")
    d.arrow(e, f)
    d.arrow(f, a, label="longer text")
    d.save(OUT / "diagram-write-loop.excalidraw")


def where():
    p = m.gpt_parts()
    tot = sum(p.values())
    d = Diagram()
    d.title("Where GPT-2 small keeps its numbers")
    root = d.box(f"{tot / 1e6:.1f} million\nparameters", 0, 1, "gray")
    t = d.box(f"Token table\n{p['token table'] / 1e6:.1f} million", 1, 0, "blue")
    a = d.box(f"Attention\n{p['attention'] / 1e6:.1f} million", 1, 1, "purple")
    ml = d.box(f"MLPs\n{p['MLP'] / 1e6:.1f} million", 1, 2, "red")
    for x in (t, a, ml):
        d.arrow(root, x)
    d.note("Position table and norms add about 0.8 million.", near=root, side="b")
    d.save(OUT / "diagram-where-params.excalidraw")


if __name__ == "__main__":
    loop()
    where()
