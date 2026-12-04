# 레슨 07/02 도해: 질의-키-값이 가중 평균으로 이어지는 길과 트랜스포머 블록의 구성을 그린다
import importlib.util
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "scripts"))
from excal import Diagram  # noqa: E402

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"


def attention():
    d = Diagram(numbered=True)
    d.title("Attention in three steps")
    a = d.box("Score\nquery . each key", 0, 0, "blue")
    b = d.box("Softmax\nweights sum to 1", 1, 0, "purple")
    c = d.box("Mix\nweights x values", 2, 0, "green")
    d.arrow(a, b, label="scale")
    d.arrow(b, c)
    d.note("A new mix for every query.", near=b, side="b")
    d.save(OUT / "diagram-attention-steps.excalidraw")


def block():
    d = Diagram(numbered=True)
    d.title("One transformer block")
    a = d.box("Tokens\n+ positions", 0, 0, "blue")
    b = d.box("Masked\nattention", 1, 0, "purple")
    c = d.box("Feed-forward\nlayer", 2, 0, "orange")
    e = d.box("Next layer", 2, 1, "green")
    d.arrow(a, b)
    d.arrow(b, c, label="add input back")
    d.arrow(c, e, label="add input back")
    d.note("Stack many blocks.", near=e, side="l")
    d.save(OUT / "diagram-transformer-block.excalidraw")


if __name__ == "__main__":
    attention()
    block()
