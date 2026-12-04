# 레슨 05/04 도해: 에이전트와 환경이 행동과 보상을 주고받는 고리, 그리고 Q 값을 한 번 고치는 순서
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


def agent_loop():
    d = Diagram()
    d.title("The reward loop")
    a = d.box("Agent\npicks a move", 0, 0, "blue")
    w = d.box(f"Corridor of\n{m.GOAL + 1} cells", 2, 0, "gray")
    r = d.box("New cell and\na reward", 1, 1, "yellow")
    d.arrow(a, w, label="move")
    d.arrow(w, r)
    d.arrow(r, a, label="learn")
    d.save(OUT / "diagram-reward-loop.excalidraw")


def q_update():
    d = Diagram()
    d.title("One Q-learning update")
    a = d.box("Look up Q for\nthis cell", 0, 0, "blue", step=1)
    b = d.box("Move, see the\nreward", 1, 0, "yellow", step=2)
    c = d.box("Compare with reward\nplus best next Q", 2, 0, "purple", step=3)
    e = d.box("Nudge Q toward\nthat target", 1, 1, "green", step=4)
    d.arrow(a, b)
    d.arrow(b, c)
    d.arrow(c, e)
    d.save(OUT / "diagram-q-update.excalidraw")


if __name__ == "__main__":
    agent_loop()
    q_update()
