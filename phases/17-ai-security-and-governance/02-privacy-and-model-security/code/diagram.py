# 레슨 17/02 도해: 패턴 redaction 의 세 결과와 모델 파일을 불러올 때 일어나는 일을 Excalidraw 로 그린다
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


def redaction():
    s = m.score()
    d = Diagram()
    d.title("What a pattern does to a log line")
    a = d.box("Log line\nbefore logging", 0, 1, "gray")
    b = d.box(f"Hidden: {s['caught']}\nemail and phone", 1, 0, "green")
    c = d.box(f"Damaged: {s['false_hits']}\na date looks like a phone", 1, 1, "red")
    e = d.box(f"Missed: {s['missed']}\nname and address", 1, 2, "red")
    for t in (b, c, e):
        d.arrow(a, t)
    d.note("Patterns see shapes, not meaning.", near=a, side="b")
    d.save(OUT / "diagram-redaction-outcomes.excalidraw")


def loading():
    d = Diagram()
    d.title("Opening a downloaded model file")
    f = d.box("Model file\nfrom a public hub", 0, 1, "yellow")
    p = d.box("pickle.loads\nruns its code", 1, 0, "red")
    s = d.box("safe_loads\nrefuses any global", 1, 1, "blue")
    n = d.box("Plain numbers\nload fine", 2, 1, "green")
    d.arrow(f, p, label="trusts it")
    d.arrow(f, s, label="checks it")
    d.arrow(s, n, label="numbers only")
    d.note("A file of numbers has no code to run.", near=n, side="b")
    d.save(OUT / "diagram-model-file.excalidraw")


if __name__ == "__main__":
    redaction()
    loading()
