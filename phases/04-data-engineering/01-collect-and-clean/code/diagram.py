# 레슨 04/01 도해: 정중한 수집 흐름과 정리 단계 순서를 Excalidraw 로 그린다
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


def collect():
    d = Diagram(numbered=True)
    d.title("A polite fetch")
    a = d.box("Read the site's\nrobots.txt", 0, 0, "blue")
    b = d.box("Allowed?", 1, 0, "yellow", shape="diamond")
    c = d.box("Fetch, then\nparse the page", 2, 0, "green")
    x = d.box("Stop. Do not\ncollect it.", 1, 1, "red")
    d.arrow(a, b)
    d.arrow(b, c, label="yes")
    d.arrow(b, x, label="no")
    d.note("Wait between requests.", near=c, side="b")
    d.save(OUT / "diagram-polite-fetch.excalidraw")


def steps():
    s = m.stages(m.RAW)
    d = Diagram(numbered=True)
    d.title("Four cleaning steps")
    prev = d.box(f"Raw table\n{len(s[0])} rows", 0, 0, "gray", step=1)
    names = ["Drop repeats", "Text to numbers", "Impossible ages\nbecome missing", "One spelling\nper city"]
    boxes = [prev] + [d.box(n, (i + 1) % 3, (i + 1) // 3, "purple", step=i + 2) for i, n in enumerate(names)]
    end = d.box(f"Clean table\n{len(s[-1])} rows", 2, 1, "green", step=6)
    for u, v in zip(boxes, boxes[1:] + [end]):
        d.arrow(u, v)
    d.note("Missing values appear here.", near=boxes[3], side="b")
    d.save(OUT / "diagram-cleaning-steps.excalidraw")


if __name__ == "__main__":
    collect()
    steps()
