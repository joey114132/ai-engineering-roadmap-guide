# 레슨 18/04 도해: 좋아요 행렬에서 held-out 으로 적중률을 재는 흐름과 인기 순위 기준선을 못 넘으면 배포하지 않는 관문을 Excalidraw 로 그린다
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
R = m.compare()


def flow():
    d = Diagram(numbered=True)
    d.title("Measure a recommender honestly")
    a = d.box("Likes matrix\n300 users, 60 items", 0, 0, "yellow", step=1)
    b = d.box("Hide one liked\nitem per user", 1, 0, "purple", step=2)
    c = d.box("Score every item,\nskip liked ones", 2, 0, "blue", step=3)
    e = d.box("Top 10 list", 2, 1, "blue", step=4)
    f = d.box("Hit if the hidden\nitem is in the list", 1, 1, "green", step=5)
    d.arrow(a, b)
    d.arrow(b, c)
    d.arrow(c, e)
    d.arrow(e, f)
    d.note("The model never sees the hidden item.", near=b, side="b")
    d.save(OUT / "diagram-holdout-flow.excalidraw")


def gate():
    d = Diagram()
    d.title("The popularity gate")
    p = d.box(f"Popularity top 10\nhit rate {R['popularity']:.2f}", 0, 1, "gray")
    g = d.box("Clear win?", 1, 1, "blue")
    y = d.box(f"Item-item {R['item_item']:.2f}\nkeep", 2, 0, "green")
    n = d.box(f"Plain SVD {R['svd']:.2f}\nbelow the bar", 2, 2, "red")
    d.arrow(p, g)
    d.arrow(g, y, label="yes")
    d.arrow(g, n, label="no")
    d.note("The baseline is the bar.", near=g, side="b")
    d.save(OUT / "diagram-popularity-gate.excalidraw")


if __name__ == "__main__":
    flow()
    gate()
