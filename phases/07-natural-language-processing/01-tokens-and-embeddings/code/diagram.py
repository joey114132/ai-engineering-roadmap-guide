# 레슨 07/01 도해: 글자가 토큰과 벡터가 되는 길과 BPE 가 가장 흔한 쌍을 이어 붙이는 반복을 그린다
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
MERGES = m.learn_bpe(m.WORDS, 7)


def pipeline():
    d = Diagram(numbered=True)
    d.title("From text to numbers")
    a = d.box("Text\nwalking", 0, 0, "blue")
    b = d.box("Tokens\n" + " | ".join(m.encode("walking", MERGES)), 1, 0, "purple")
    c = d.box("Embeddings\none vector per token", 2, 0, "green")
    d.arrow(a, b, label="split")
    d.arrow(b, c, label="look up")
    d.note("Unseen words still split into known pieces.", near=b, side="b")
    d.save(OUT / "diagram-text-to-vectors.excalidraw")


def bpe():
    first = MERGES[0]
    d = Diagram(numbered=True)
    d.title("Byte-pair encoding")
    a = d.box("Count neighbouring\npairs", 0, 0, "blue")
    b = d.box(f"Glue the top pair\n{first[0]} + {first[1]} first", 1, 0, "purple")
    c = d.box("A new token\njoins the list", 2, 0, "green")
    d.arrow(a, b)
    d.arrow(b, c)
    d.arrow(c, a, label=f"repeat {len(MERGES)} times")
    d.note("Common pieces become single tokens.", near=b, side="b")
    d.save(OUT / "diagram-bpe-loop.excalidraw")


if __name__ == "__main__":
    pipeline()
    bpe()
