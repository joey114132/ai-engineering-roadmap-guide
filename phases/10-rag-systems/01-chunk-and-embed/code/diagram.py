# 레슨 10/01 도해: 파일에서 청크와 벡터까지의 흐름, 고정 길이 청크와 문장 청크의 결과 비교를 Excalidraw 로 그린다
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
T = m.clean(m.RAW)


def flow():
    d = Diagram(numbered=True)
    d.title("From a file to searchable vectors")
    a = d.box("Raw file\nbroken lines", 0, 0, "gray")
    b = d.box("Clean text\none line", 1, 0, "blue")
    c = d.box("Chunks\nsmall passages", 2, 0, "yellow")
    e = d.box("Vectors\none per chunk", 3, 0, "green")
    d.arrow(a, b, label="clean")
    d.arrow(b, c, label="cut")
    d.arrow(c, e, label="embed")
    d.note("Retrieval can only find what these steps kept.", near=c, side="b")
    d.save(OUT / "diagram-file-to-vectors.excalidraw")


def cuts():
    fx, sn = m.fixed_chunks(T, m.SIZE, m.OVERLAP), m.sentence_chunks(T, m.SIZE)
    d = Diagram()
    d.title("Two ways to cut the same text")
    s = d.box("Same clean text", 0, 1, "gray")
    a = d.box(f"Fixed size\n{len(fx)} chunks\n{m.cut_count(T, fx)} sentences cut", 1, 0, "red")
    b = d.box(f"Whole sentences\n{len(sn)} chunks\n{m.cut_count(T, sn)} sentences cut", 1, 2, "green")
    d.arrow(s, a)
    d.arrow(s, b)
    d.note("A cut sentence can lose its answer.", near=a, side="r")
    d.save(OUT / "diagram-two-cuts.excalidraw")


if __name__ == "__main__":
    flow()
    cuts()
