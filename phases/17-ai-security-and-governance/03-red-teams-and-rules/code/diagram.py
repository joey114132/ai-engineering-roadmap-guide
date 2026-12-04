# 레슨 17/03 도해: red team 반복 고리와 위험 대장 한 줄이 통제와 담당과 날짜로 이어지는 모습을 Excalidraw 로 그린다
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


def loop():
    d = Diagram(numbered=True)
    d.title("The red-team loop")
    a = d.box(f"{len(m.ATTACKS)} attack prompts\nwith a secret canary", 0, 0, "yellow", step=1)
    b = d.box("Run them on\nthe model", 1, 0, "purple", step=2)
    c = d.box(f"Count leaks\n{m.success_count(False)} of {len(m.ATTACKS)}", 2, 0, "red", step=3)
    e = d.box("Add a guard,\nrun again", 2, 1, "blue", step=4)
    f = d.box(f"Leaks now\n{m.success_count(True)} of {len(m.ATTACKS)}", 1, 1, "green", step=5)
    d.arrow(a, b)
    d.arrow(b, c)
    d.arrow(c, e)
    d.arrow(e, f)
    d.note("Keep the attack that still works.", near=f, side="b")
    d.save(OUT / "diagram-red-team-loop.excalidraw")


def register():
    d = Diagram()
    d.title("One row of a risk register")
    r = d.box("Risk\nprompt injection", 0, 1, "red")
    c = d.box("Control in the repo\ntool allowlist", 1, 0, "green")
    o = d.box("Owner role\nplatform lead", 1, 1, "blue")
    w = d.box("Review date\nand NIST function", 1, 2, "gray")
    for t in (c, o, w):
        d.arrow(r, t)
    d.note(f"Gap: {', '.join(m.register_gaps(m.REGISTER))} has no control.", near=r, side="b")
    d.save(OUT / "diagram-risk-row.excalidraw")


if __name__ == "__main__":
    loop()
    register()
