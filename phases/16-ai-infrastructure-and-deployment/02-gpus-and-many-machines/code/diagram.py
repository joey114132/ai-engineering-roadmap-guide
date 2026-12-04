# 레슨 16/02 도해: 배치를 나눠 각 워커가 기울기를 구하고 평균 내는 한 걸음의 흐름과, 워커가 늘 때 계산과 통신이 나뉘는 모습을 Excalidraw 로 그린다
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


def step():
    d = Diagram(numbered=True)
    d.title("One data-parallel step")
    b = d.box(f"Batch of {m.BATCH}\nsplit in 4 shards", 0, 0, "yellow")
    g = d.box("Each GPU\nfinds its own\ngradient", 1, 0, "blue")
    a = d.box("All-reduce\naverage them", 2, 0, "purple")
    u = d.box("Every GPU takes\nthe same step", 2, 1, "green")
    d.arrow(b, g, label="deal out")
    d.arrow(g, a, label="send")
    d.arrow(a, u, label="average back")
    d.note("Same weights on every GPU.", near=u, side="b")
    d.save(OUT / "diagram-parallel-step.excalidraw")


def split():
    d = Diagram()
    d.title("Compute shrinks, talking does not")
    for k, row in ((1, 0), (4, 1), (16, 2)):
        c = m.BATCH * m.T_EX / k
        t = m.step_time(k) - c
        d.box(f"{k} GPU{'s' if k > 1 else ''}\ncompute {c:.0f} ms\ncommunicate {t:.0f} ms", 0, row, "blue" if k == 1 else "yellow" if k == 4 else "red")
    d.note("Communication caps the speedup.", 0, 3)
    d.save(OUT / "diagram-compute-vs-comms.excalidraw")


if __name__ == "__main__":
    step()
    split()
