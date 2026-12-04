# 레슨 08/03 도해: LoRA 덧판이 얼려 둔 가중치 옆에서 더해지는 구조와, 이상치 하나가 반올림 단계를 키우는 과정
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


def lora():
    d = Diagram()
    d.title("LoRA: freeze the big, train the small")
    x = d.box("Input x", 0, 1, "blue")
    w = d.box(f"Frozen W\n{4096 * 4096 / 1e6:.1f} million numbers", 1, 0, "gray")
    ab = d.box(f"Small A and B\n{m.lora_params(4096, 8):,} trained", 1, 2, "purple")
    s = d.box("Add the\ntwo results", 2, 1, "green")
    d.arrow(x, w)
    d.arrow(x, ab)
    d.arrow(w, s)
    d.arrow(ab, s)
    d.note("Example: one 4096 by 4096 layer, rank 8.", near=x, side="b")
    d.save(OUT / "diagram-lora.excalidraw")


def outlier():
    w = m.with_outlier()
    d = Diagram()
    d.title("One outlier coarsens every weight")
    a = d.box("Many small weights\nand one huge one", 0, 1, "yellow")
    b = d.box("Step size comes from\nthe largest weight", 1, 1, "purple")
    c = d.box(f"One step for all\nerror {m.quant_error(w, 8):.3f}", 2, 0, "red")
    e = d.box(f"A step per block of 64\nerror {m.quant_error(w, 8, 64):.4f}", 2, 2, "green")
    d.arrow(a, b)
    d.arrow(b, c)
    d.arrow(b, e)
    d.note("Mean error at 8 bits.", near=b, side="b")
    d.save(OUT / "diagram-outlier.excalidraw")


if __name__ == "__main__":
    lora()
    outlier()
