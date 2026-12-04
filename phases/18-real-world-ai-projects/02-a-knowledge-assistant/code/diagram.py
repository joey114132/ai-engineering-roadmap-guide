# 레슨 18/02 도해: 문서에서 인용된 답까지 이어지는 RAG 흐름과 점수가 낮으면 not found 로 가는 갈림길을 Excalidraw 로 그린다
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
    d.title("From documents to a cited answer")
    a = d.box(f"{len(m.DOCS)} documents", 0, 0, "yellow", step=1)
    b = d.box("Cut into chunks\nwith overlap", 1, 0, "purple", step=2)
    c = d.box("Turn each chunk\ninto a vector", 2, 0, "purple", step=3)
    e = d.box("Find chunks\nnearest the question", 2, 1, "blue", step=4)
    f = d.box("Answer from the\ntop chunk, cite it", 1, 1, "green", step=5)
    d.arrow(a, b)
    d.arrow(b, c)
    d.arrow(c, e)
    d.arrow(e, f)
    d.note("Only the chunks answer, never memory.", near=f, side="b")
    d.save(OUT / "diagram-rag-pipeline.excalidraw")


def branch():
    d = Diagram()
    d.title("When nothing is close enough")
    q = d.box("Question", 0, 1, "gray")
    s = d.box("Best score\nvs floor 0.15", 1, 1, "blue")
    y = d.box("Above: answer\nwith [source#chunk]", 2, 0, "green")
    n = d.box('Below: say\n"not found"', 2, 2, "yellow")
    d.arrow(q, s)
    d.arrow(s, y, label="close")
    d.arrow(s, n, label="far")
    d.note("A wrong guess is worse than no answer.", near=n, side="b")
    d.save(OUT / "diagram-not-found.excalidraw")


if __name__ == "__main__":
    pipeline()
    branch()
