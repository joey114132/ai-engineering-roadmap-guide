# 레슨 12/01 도해: 체인은 한 줄로만 가고 그래프는 검사 결과에 따라 되돌아간다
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


def chain():
    d = Diagram(numbered=True)
    d.title("A chain is one fixed line")
    q = d.box("Question", 0, 0, "blue")
    r = d.box("Find a sentence", 1, 0, "purple")
    a = d.box(f"Answer\ncovers {m.covered(m.SENTS[:1])} of {len(m.KEYS)} keys", 2, 0, "red")
    d.arrow(q, r)
    d.arrow(r, a)
    d.note("Each step runs once, in order.", near=r, side="b")
    d.save(OUT / "diagram-chain.excalidraw")


def graph():
    d = Diagram()
    d.title("A graph can go back")
    dr = d.box("Draft", 0, 0, "purple")
    ck = d.box("Check keys", 1, 0, "yellow", shape="diamond")
    rv = d.box("Revise", 2, 0, "purple")
    end = d.box(f"Done\n{len(m.KEYS)} of {len(m.KEYS)} keys", 1, 1, "green")
    d.arrow(dr, ck)
    d.arrow(ck, rv, label="key missing")
    d.arrow(rv, ck, label="ask again")
    d.arrow(ck, end, label="none missing")
    d.note("The check picks the next node.", near=dr, side="b")
    d.save(OUT / "diagram-graph.excalidraw")


if __name__ == "__main__":
    chain()
    graph()
