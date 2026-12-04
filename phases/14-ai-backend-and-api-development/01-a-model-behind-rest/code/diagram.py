# 레슨 14/01 도해: 요청 하나가 라우터와 핸들러를 지나 상태 코드로 돌아오는 길, 그리고 상태 코드를 고르는 순서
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
    api = m.Api()
    status, body = api.handle(*m.DEMO[1])
    d = Diagram(numbered=True)
    d.title("One request, one answer")
    a = d.box("Client sends\nPOST /predictions\n+ JSON body", 0, 0, "blue", step=1)
    b = d.box("Router picks the\nhandler from\nmethod + path", 1, 0, "purple", step=2)
    c = d.box("Handler checks the\nbody, runs the model", 1, 1, "yellow", step=3)
    r = d.box(f"{status} + JSON\n{body['label']}, {body['score']}", 0, 1, "green", step=4)
    d.arrow(a, b)
    d.arrow(b, c)
    d.arrow(c, r)
    d.save(OUT / "diagram-request.excalidraw")


def codes():
    d = Diagram()
    d.title("Which status code?")
    p = d.box("Path known?", 0, 0, "gray", shape="diamond")
    n = d.box("404", 1, 0, "red")
    q = d.box("Method allowed?", 0, 1, "gray", shape="diamond")
    o = d.box("405", 1, 1, "red")
    v = d.box("Body valid?", 0, 2, "gray", shape="diamond")
    e = d.box("400 or 422", 1, 2, "red")
    k = d.box("200 or 201", 0, 3, "green")
    d.arrow(p, n, label="no")
    d.arrow(p, q, label="yes")
    d.arrow(q, o, label="no")
    d.arrow(q, v, label="yes")
    d.arrow(v, e, label="no")
    d.arrow(v, k, label="yes")
    d.save(OUT / "diagram-codes.excalidraw")


if __name__ == "__main__":
    path()
    codes()
