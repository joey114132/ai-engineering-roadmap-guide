# 레슨 06/03 도해: 풀어 놓은 RNN 의 기억 흐름과 게이트 셀의 세 문(forget, input, output)을 그린다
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


def unrolled():
    d = Diagram(numbered=True)
    d.title("A plain RNN unrolled")
    a = d.box("Step 1\nthe pulse", 0, 0, "blue")
    b = d.box("Step 2\nhalf is left", 1, 0, "yellow")
    c = d.box(f"Step 12\n{m.remembered(m.rnn_run, 12):.4f} is left", 2, 0, "red")
    d.arrow(a, b, label="x 0.5")
    d.arrow(b, c, label="x 0.5 ...")
    d.note("The memory is multiplied again at every step.", near=b, side="b")
    d.save(OUT / "diagram-rnn-unrolled.excalidraw")


def gates():
    d = Diagram()
    d.title("A gated cell")
    mem = d.box("Cell memory", 1, 1, "purple")
    f = d.box("Forget gate\nkeep the old?", 0, 0, "yellow")
    i = d.box("Input gate\nwrite the new?", 1, 0, "blue")
    o = d.box("Output gate\nshow it?", 2, 0, "green")
    d.arrow(f, mem)
    d.arrow(i, mem)
    d.arrow(mem, o)
    d.note(f"Memory keeps {0.95 ** 23:.2f} after 23 forget steps; the output gate shows {m.remembered(m.lstm_run, 24):.2f}", near=mem, side="b")
    d.save(OUT / "diagram-gates.excalidraw")


if __name__ == "__main__":
    unrolled()
    gates()
