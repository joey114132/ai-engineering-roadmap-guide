# 레슨 10/02 도해: 질문이 두 검색을 거쳐 합쳐지고 재정렬되는 흐름과, 두 검색이 서로의 빈틈을 메우는 모습을 그린다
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
Q, D = m.QUERY, m.DOCS
DENSE, BM = m.dense_rank(Q, D), m.bm25_rank(Q, D)
FUSED = m.rrf([DENSE, BM])


def pipeline():
    d = Diagram(numbered=True)
    d.title("One question through the pipeline")
    q = d.box(f'Question\n"{Q}"', 0, 1, "gray")
    a = d.box("Meaning search\nsame idea", 1, 0, "blue")
    b = d.box("Keyword search\nsame words", 1, 2, "purple")
    f = d.box(f"Fuse the lists\ntop two: {FUSED[0]} and {FUSED[1]}", 2, 1, "yellow")
    r = d.box(f"Rerank\nbest: doc {m.rerank(Q, D, FUSED[:4])[0]}", 3, 1, "green")
    d.arrow(q, a)
    d.arrow(q, b)
    d.arrow(a, f)
    d.arrow(b, f)
    d.arrow(f, r, label="read pairs")
    d.save(OUT / "diagram-hybrid-pipeline.excalidraw")


def gaps():
    d = Diagram()
    d.title("Each search covers the other's gap")
    a = d.box(f"Meaning search\nfirst: doc {DENSE[0]}", 0, 0, "blue")
    b = d.box(f"Keyword search\nfirst: doc {BM[0]}", 0, 2, "purple")
    x = d.box("Finds synonyms\nmisses the code E1234", 1, 0, "red")
    y = d.box("Finds the exact code\nmisses synonyms", 1, 2, "green")
    d.arrow(a, x)
    d.arrow(b, y)
    d.note("Fusing both keeps the right answer in the top two.", near=y, side="b")
    d.save(OUT / "diagram-search-gaps.excalidraw")


if __name__ == "__main__":
    pipeline()
    gaps()
