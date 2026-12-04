# 레슨 18/01 도해: 한 턴이 기록을 자르고 모델을 부르고 로그를 남기는 흐름과 사실을 고정하는 길을 Excalidraw 로 그린다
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


def turn():
    d = Diagram(numbered=True)
    d.title("One chat turn, owned by your code")
    a = d.box("Full history\nin your app", 0, 0, "yellow", step=1)
    b = d.box(f"Trim to the newest\n{m.MAX_CHARS} characters", 1, 0, "purple", step=2)
    c = d.box("Call the model\nstream words", 2, 0, "blue", step=3)
    e = d.box("Log a JSON line\nsizes and time", 2, 1, "green", step=4)
    d.arrow(a, b)
    d.arrow(b, c, label="sent")
    d.arrow(c, e)
    d.note("The model keeps nothing between calls.", near=b, side="b")
    d.save(OUT / "diagram-chat-turn.excalidraw")


def pin():
    d = Diagram()
    d.title("Trimming forgets, pinning remembers")
    s = d.box('Turn 1: "my name\nis Mina"', 0, 1, "gray")
    f = d.box("Dropped from the\nwindow by turn 4", 1, 0, "red")
    p = d.box("Pinned in the\nsystem prompt", 1, 1, "green")
    r1 = d.box('Turn 6 reply:\n"I do not know"', 2, 0, "red")
    r2 = d.box('Turn 6 reply:\n"Your name is Mina"', 2, 1, "green")
    d.arrow(s, f, label="no pin")
    d.arrow(s, p, label="pin")
    d.arrow(f, r1)
    d.arrow(p, r2)
    d.save(OUT / "diagram-pin-fact.excalidraw")


if __name__ == "__main__":
    turn()
    pin()
