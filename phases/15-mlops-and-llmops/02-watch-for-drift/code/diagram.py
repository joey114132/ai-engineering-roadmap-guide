# 레슨 15/02 도해: 기준 데이터와 실시간 창을 비교해 경보를 내는 흐름, 입력 점검과 정확도 점검의 속도 차이를 Excalidraw 로 그린다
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


def flow():
    ref, windows = m.make_stream()
    rows = m.watch(ref, windows)
    first = next(r for r in rows if r["alert"])
    d = Diagram(numbered=True)
    d.title("Compare every live window to training")
    r = d.box("Reference\ntraining data", 0, 0, "blue")
    w = d.box(f"Live window\n{len(windows[0])} requests", 0, 1, "yellow")
    p = d.box("PSI\nhow far apart", 1, 0.5, "purple")
    a = d.box(f"Alert if PSI\n> {m.THRESHOLD}", 2, 0.5, "red")
    d.arrow(r, p, label="the baseline")
    d.arrow(w, p, label="what arrives")
    d.arrow(p, a, label="too far")
    d.note(f"Window {first['window']} here: PSI {first['psi']:.2f}.", near=a, side="b")
    d.save(OUT / "diagram-drift-flow.excalidraw")


def speed():
    d = Diagram()
    d.title("Inputs are known first")
    q = d.box("Live request\narrives", 0, 0.5, "yellow")
    i = d.box("Input drift check\nneeds no labels", 1, 0, "green")
    c = d.box("Accuracy check\nneeds the true answer", 1, 1, "gray")
    d.arrow(q, i, label="now")
    d.arrow(q, c, label="later")
    d.note("Labels may arrive weeks after.", near=c, side="b")
    d.save(OUT / "diagram-input-first.excalidraw")


if __name__ == "__main__":
    flow()
    speed()
