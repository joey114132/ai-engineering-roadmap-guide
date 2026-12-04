# 레슨 02/01 도해: 낱말이 dict 와 heap 을 지나 상위 k 개가 되는 흐름과 리스트 탐색 대 dict 조회를 Excalidraw 로 그린다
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
W = m.TEXT.split()


def flow():
    d = Diagram(numbered=True)
    d.title("From words to the top 3")
    a = d.box(f"{len(W)} words\nin a list", 0, 0, "blue", step=1)
    b = d.box(f"dict counts\n{len(m.count_words(W))} different words", 1, 0, "purple", step=2)
    c = d.box("heap keeps\nthe best 3", 2, 0, "purple", step=3)
    e = d.box(f"top 3: {m.top_k(W, 3)[0][0]} {m.top_k(W, 3)[0][1]},\n{m.top_k(W, 3)[1][0]} {m.top_k(W, 3)[1][1]}, {m.top_k(W, 3)[2][0]} {m.top_k(W, 3)[2][1]}", 1, 1, "green", step=4)
    d.arrow(a, b, label="count")
    d.arrow(b, c, label="push")
    d.arrow(c, e)
    d.note("The weakest of the best sits on top, ready to leave.", near=e, side="b")
    d.save(OUT / "diagram-words-to-top-k.excalidraw")


def find():
    d = Diagram()
    d.title("Finding one word")
    s = d.box("Find 'model'\namong 1000 words", 0, 1, "gray")
    a = d.box("List: look at items\nuntil it matches", 1, 0, "red")
    b = d.box("Dict: jump straight\nto its slot", 1, 2, "green")
    d.arrow(s, a)
    d.arrow(s, b)
    d.note("Up to 1000 steps against 1.", near=s, side="b")
    d.save(OUT / "diagram-list-vs-dict.excalidraw")


if __name__ == "__main__":
    flow()
    find()
