# 레슨 18/03 도해: 복사본 폴더 안에서 패치를 쓰고 고정 명령으로 테스트하는 루프와 폴더 밖 경로를 막는 검사를 Excalidraw 로 그린다
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "scripts"))
from excal import Diagram  # noqa: E402

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"


def loop():
    d = Diagram(numbered=True)
    d.title("The fix loop: at most 3 attempts")
    a = d.box("Copy of the task\nfolder (buggy code)", 0, 0, "yellow", step=1)
    b = d.box("Model proposes\na new solution.py", 1, 0, "purple", step=2)
    c = d.box("Fixed command:\npytest with a timeout", 2, 0, "blue", step=3)
    e = d.box("Tests pass: stop", 2, 1, "green", step=4)
    f = d.box("Tests fail: try again", 1, 1, "red", step=4)
    d.arrow(a, b)
    d.arrow(b, c, label="write")
    d.arrow(c, e, label="ok")
    d.arrow(c, f, label="fail")
    d.note("The model never picks the command.", near=c, side="t")
    d.save(OUT / "diagram-fix-loop.excalidraw")


def sandbox():
    d = Diagram()
    d.title("Every path is resolved first")
    p = d.box("Path from model", 0, 1, "gray")
    r = d.box("Resolve the path,\ncheck the folder", 1, 1, "blue")
    y = d.box('"solution.py"\nallowed', 2, 0, "green")
    n = d.box('"../evil.txt"\nPermissionError', 2, 2, "red")
    d.arrow(p, r)
    d.arrow(r, y, label="inside")
    d.arrow(r, n, label="outside")
    d.note("Tools are the only door to your files.", near=n, side="b")
    d.save(OUT / "diagram-path-check.excalidraw")


if __name__ == "__main__":
    loop()
    sandbox()
