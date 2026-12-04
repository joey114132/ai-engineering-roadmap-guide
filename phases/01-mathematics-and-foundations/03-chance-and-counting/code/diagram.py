# 레슨 01/03 도해: 메일 만 통을 세어 스팸 확률을 구하는 흐름과 확률을 구하는 네 단계를 Excalidraw 로 그린다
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
C = m.counts(10_000, 0.02, 0.99, 0.05)


def mails():
    d = Diagram()
    d.title("Count the flagged pile")
    a = d.box("10,000 emails", 0, 1, "gray")
    s = d.box(f"Spam flagged\n{C['spam_flagged']}", 1, 0, "green")
    g = d.box(f"Good but flagged\n{C['good_flagged']}", 1, 2, "red")
    r = d.box(f"Spam share of the\nflagged pile: {C['spam_flagged']} of {C['spam_flagged'] + C['good_flagged']}", 2, 1, "yellow")
    d.arrow(a, s)
    d.arrow(a, g)
    d.arrow(s, r)
    d.arrow(g, r)
    d.note("Most flagged mail is good.", near=r, side="b")
    d.save(OUT / "diagram-flagged-pile.excalidraw")


def steps():
    d = Diagram(numbered=True)
    d.title("A probability is two counts")
    a = d.box("Say the event\nsum is 7", 0, 0, "blue", step=1)
    b = d.box("Count the ways\nit happens: 6", 1, 0, "purple", step=2)
    c = d.box("Count all outcomes\ntwo dice: 36", 2, 0, "purple", step=3)
    e = d.box("Divide\n6 / 36 = 1/6", 1, 1, "green", step=4)
    d.arrow(a, b)
    d.arrow(b, c)
    d.arrow(c, e)
    d.note("To count all outcomes, list them or use choose(n, k).", near=e, side="b")
    d.save(OUT / "diagram-two-counts.excalidraw")


if __name__ == "__main__":
    mails()
    steps()
