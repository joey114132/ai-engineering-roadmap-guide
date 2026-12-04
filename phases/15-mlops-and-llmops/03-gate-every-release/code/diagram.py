# 레슨 15/03 도해: 후보와 기준이 골든 세트를 거쳐 gate 에서 통과 또는 차단되는 흐름, 평균이 오른 채 막히는 경우를 Excalidraw 로 그린다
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
ROWS = m.make_rows()


def flow():
    d = Diagram(numbered=True)
    d.title("No release skips the gate")
    c = d.box("Candidate\nmodel", 0, 0, "blue", step=1)
    g = d.box(f"Golden set\n{len(ROWS)} labelled\nexamples", 1, 0, "yellow", step=2)
    t = d.box("Gate\noverall + slices", 2, 0, "purple", step=3)
    ok = d.box("PASS\ndeploy goes on", 2, 1, "green", step=4)
    no = d.box("BLOCKED\nexit code 1", 1, 1, "red", step=5)
    d.arrow(c, g, label="scored on")
    d.arrow(g, t, label="vs baseline")
    d.arrow(t, ok, label="all clear")
    d.arrow(t, no, label="any miss")
    d.save(OUT / "diagram-release-gate.excalidraw")


def hidden():
    cand = m.CANDIDATES["tuned for the majority"]
    b, c = m.scores(m.BASELINE, ROWS), m.scores(cand, ROWS)
    d = Diagram()
    d.title("The average can hide a slice")
    s = d.box("Candidate tuned\nfor the majority", 0, 0.5, "blue")
    o = d.box(f"Overall {c['overall']:.3f}\nbaseline {b['overall']:.3f}", 1, 0, "green")
    r = d.box(f"Rare slice {c['rare']:.3f}\nbaseline {b['rare']:.3f}", 1, 1, "red")
    d.arrow(s, o, label="looks better")
    d.arrow(s, r, label="but")
    d.note("The slice rule blocks it.", near=r, side="b")
    d.save(OUT / "diagram-average-hides-slice.excalidraw")


if __name__ == "__main__":
    flow()
    hidden()
