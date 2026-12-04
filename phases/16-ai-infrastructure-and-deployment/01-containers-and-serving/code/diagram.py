# 레슨 16/01 도해: 이미지에서 컨테이너와 복제본으로 트래픽이 가는 길, 요청이 한 batch 로 묶여 모델을 한 번 부르는 길을 Excalidraw 로 그린다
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


def path():
    d = Diagram(numbered=True)
    d.title("From a file to live traffic")
    i = d.box("Image\ncode, model,\nlibraries", 0, 0, "blue")
    c = d.box("Container\nloads the model", 1, 0, "purple")
    r = d.box("Ready?", 2, 0, "yellow", shape="diamond")
    p = d.box("Replicas\nKubernetes keeps\ntwo running", 2, 1, "green")
    d.arrow(i, c, label="start")
    d.arrow(c, r, label="loaded")
    d.arrow(r, p, label="yes: traffic")
    d.note("Not ready means no requests yet.", near=r, side="t")
    d.save(OUT / "diagram-image-to-traffic.excalidraw")


def batch():
    d = Diagram(numbered=True)
    d.title("One model call for many requests")
    q = d.box("Requests wait\nup to 10 ms", 0, 0, "yellow")
    b = d.box("Batch of up to 8", 1, 0, "purple")
    c = d.box(f"One call costs\n{m.SETUP:.0f} + {m.PER_ITEM:.0f} per item", 2, 0, "blue")
    a = d.box("Each caller gets\nits own answer", 2, 1, "green")
    d.arrow(q, b, label="full or 10 ms")
    d.arrow(b, c, label="one call")
    d.arrow(c, a, label="split")
    d.save(OUT / "diagram-batching.excalidraw")


if __name__ == "__main__":
    path()
    batch()
