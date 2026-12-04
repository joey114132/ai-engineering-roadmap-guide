# 레슨 08/02 도해: 프롬프트 시험 고리와 컨텍스트 창에 무엇이 들어가는지를 Excalidraw 로 그린다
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


def test_loop():
    d = Diagram(numbered=True)
    d.title("Test a prompt before you trust it")
    a = d.box("Prompt wording\nand known cases", 0, 0, "blue", step=1)
    b = d.box("Model answers\neach case", 1, 0, "purple", step=2)
    c = d.box("Count exact\nmatches", 2, 0, "yellow", step=3)
    e = d.box(f"Keep the best:\n{m.best_prompt()}", 2, 1, "green", step=4)
    d.arrow(a, b)
    d.arrow(b, c)
    d.arrow(c, e, label="highest score")
    d.note("Change one thing, run again.", near=a, side="b")
    d.save(OUT / "diagram-prompt-test-loop.excalidraw")


def window():
    kept, used = m.fit(m.chat(), 40)
    d = Diagram()
    d.title("What fits in the window")
    s = d.box("System message\nalways kept", 0, 0, "green")
    o = d.box("Oldest messages\ndropped first", 0, 1, "red")
    n = d.box("Newest messages\nkept", 0, 2, "blue")
    w = d.box(f"Window\n{used} of 40 words", 1, 1, "purple")
    d.arrow(s, w)
    d.arrow(o, w, label="if room")
    d.arrow(n, w)
    d.note("A fact only in a dropped message is gone.", near=w, side="b")
    d.save(OUT / "diagram-window.excalidraw")


if __name__ == "__main__":
    test_loop()
    window()
