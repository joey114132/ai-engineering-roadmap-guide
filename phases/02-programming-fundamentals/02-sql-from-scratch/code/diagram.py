# 레슨 02/02 도해: SELECT 가 표를 잇고 묶고 세는 순서와 JOIN 이 찾기표로 짝을 찾는 방법을 Excalidraw 로 그린다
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
JOINED = m.join(m.SAMPLES, m.LABELS, "label_id")
STATS = m.group_stats(JOINED, "name", "words")


def query():
    d = Diagram(numbered=True)
    d.title("What one SELECT does")
    a = d.box(f"FROM samples\n{len(m.SAMPLES)} rows", 0, 0, "blue", step=1)
    b = d.box(f"JOIN labels\n{len(JOINED)} rows match", 1, 0, "purple", step=2)
    c = d.box(f"GROUP BY name\n{len(STATS)} groups", 2, 0, "purple", step=3)
    e = d.box("COUNT and AVG\none row per group", 1, 1, "green", step=4)
    d.arrow(a, b)
    d.arrow(b, c)
    d.arrow(c, e)
    d.note("One review points at a label that does not exist.", near=b, side="t")
    d.save(OUT / "diagram-select-steps.excalidraw")


def lookup():
    d = Diagram()
    d.title("How a join finds its match")
    s = d.box("Sample row\nlabel_id = 2", 0, 1, "blue")
    i = d.box("Index of labels\nbuilt once", 1, 1, "purple")
    f = d.box("Found: row joined\nwith 'negative'", 2, 0, "green")
    n = d.box("Not found: dropped,\nor kept with empty", 2, 2, "red")
    d.arrow(s, i, label="look up")
    d.arrow(i, f, label="yes")
    d.arrow(i, n, label="no")
    d.note("One lookup per row, not one check per pair.", near=i, side="b")
    d.save(OUT / "diagram-join-lookup.excalidraw")


if __name__ == "__main__":
    query()
    lookup()
