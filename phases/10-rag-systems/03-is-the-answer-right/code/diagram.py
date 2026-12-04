# 레슨 10/03 도해: RAG 파이프라인에서 검색 점수와 답변 점수가 각각 어디를 재는지, 실패 원인을 가르는 흐름을 그린다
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
EV = m.evaluate()


def where():
    d = Diagram(numbered=True)
    d.title("Score each step on its own")
    q = d.box("Question", 0, 0, "gray")
    r = d.box(f"Retrieve\nrecall@3 {EV['recall@3']:.1f}\nMRR {EV['mrr']:.3f}", 1, 0, "blue")
    a = d.box(f"Answer\nfaithful {EV['faith_grounded']:.1f}", 2, 0, "green")
    d.arrow(q, r)
    d.arrow(r, a, label="top 3 passages")
    d.note("A low score tells you which step to fix.", near=r, side="b")
    d.save(OUT / "diagram-score-steps.excalidraw")


def triage():
    d = Diagram()
    d.title("Which step failed?")
    s = d.box("Wrong answer", 0, 1, "gray")
    a = d.box("Gold passage not\nin the top 3", 1, 0, "red")
    b = d.box("Gold passage there,\nanswer ignores it", 1, 1, "yellow")
    c = d.box("Answer says things\nthe passages do not", 1, 2, "purple")
    for t in (a, b, c):
        d.arrow(s, t)
    d.note("Fix retrieval, the prompt, or the grounding.", near=s, side="b")
    d.save(OUT / "diagram-triage.excalidraw")


if __name__ == "__main__":
    where()
    triage()
