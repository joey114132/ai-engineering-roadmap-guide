# 레슨 17/01 도해: 모델이 제안한 도구 호출이 gate 를 지나는 흐름과 호출별 판정을 Excalidraw 로 그린다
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


def flow():
    d = Diagram(numbered=True)
    d.title("Where the gate sits")
    a = d.box("Web page with a\nhidden instruction", 0, 0, "yellow")
    b = d.box("Model reads it\nand proposes a call", 1, 0, "purple")
    g = d.box("Gate checks the\nname and arguments", 2, 0, "blue")
    t = d.box("Tool runs only\nif allowed", 2, 1, "green")
    d.arrow(a, b, label="read")
    d.arrow(b, g, label="proposes")
    d.arrow(g, t, label="passes")
    d.note("The gate checks the call, not the model's mood.", near=g, side="t")
    d.save(OUT / "diagram-gate-flow.excalidraw")


def verdicts():
    d = Diagram()
    d.title("Three proposed calls")
    s = d.box("Calls from a\nhostile page", 0, 1, "gray")
    ok = d.box("search_docs(query)\nallowed", 1, 0, "green")
    no = d.box("send_email(to)\nunknown tool", 1, 1, "red")
    ex = d.box("search_docs(url)\nextra argument", 1, 2, "red")
    for t in (ok, no, ex):
        d.arrow(s, t)
    d.note(f"{len(m.HOSTILE)} hostile pages: the gate lets none through.", near=s, side="b")
    d.save(OUT / "diagram-gate-verdicts.excalidraw")


if __name__ == "__main__":
    flow()
    verdicts()
