# 레슨 11/02 도해: 기억을 꺼내는 점수 계산과, 의존 순서와 재시도가 있는 계획 실행 흐름을 그린다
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
Q = "which language does the user prefer for scripts"


def recall():
    top = sorted(m.Memory(m.FACTS).scores(Q, 4), reverse=True)
    d = Diagram(numbered=True)
    d.title("How a memory is recalled")
    a = d.box("Question", 0, 0, "gray")
    b = d.box(f"Score each fact\nbest {top[0][0]:.2f}, next {top[1][0]:.2f}", 1, 0, "blue")
    c = d.box("Keep the top two\nand hand them to the model", 2, 0, "green")
    d.arrow(a, b, label="share words?")
    d.arrow(b, c, label="rank")
    d.note("No shared word means no score, however new the fact is.", near=b, side="b")
    d.save(OUT / "diagram-recall.excalidraw")


def plan():
    trace = m.run_plan(m.PLAN, m.actions(fail_train=1))
    d = Diagram()
    d.title("A plan runs in dependency order")
    box = {"load": d.box("load", 0, 1, "gray"), "clean": d.box("clean", 1, 0, "blue"), "stats": d.box("stats", 1, 2, "blue"),
           "train": d.box(f"train\nfails once, then ok", 2, 0, "yellow"), "report": d.box("report\nruns last", 3, 1, "green")}
    for step, needs in m.PLAN.items():
        for n in needs:
            d.arrow(box[n], box[step])
    d.note(f"{len(trace)} runs for {len(m.PLAN)} steps: one retry.", near=box["report"], side="b")
    d.save(OUT / "diagram-plan.excalidraw")


if __name__ == "__main__":
    recall()
    plan()
