# 레슨 15/01 도해: 실행 기록이 쌓여 최고 실행을 찾는 흐름과, 바이트가 같으면 버전이 같은 규칙을 Excalidraw 로 그린다
import importlib.util
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "scripts"))
from excal import Diagram  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "assets"
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def flow():
    f = pathlib.Path(tempfile.mkdtemp()) / "runs.jsonl"
    m.sweep(f, m.LRS)
    best = m.best_run(f)
    d = Diagram(numbered=True)
    d.title("Every run leaves one line")
    t = d.box(f"Train with\nlr = {best['params']['lr']}", 0, 0, "blue")
    lg = d.box("log_run\nsettings, loss,\ndata hash", 1, 0, "purple")
    fl = d.box(f"runs.jsonl\n{len(m.LRS)} lines", 2, 0, "gray")
    b = d.box(f"best_run\nloss {best['metrics']['loss']:.3f}", 2, 1, "green")
    d.arrow(t, lg, label="finishes")
    d.arrow(lg, fl, label="appends")
    d.arrow(fl, b, label="compare")
    d.note("The failing run is logged too.", near=fl, side="t")
    d.save(OUT / "diagram-run-log.excalidraw")


def versions():
    d = Diagram()
    d.title("The bytes decide the version")
    a = d.box("weights-A", 0, 0, "blue")
    va = d.box(f"v1\n{m.digest(b'weights-A')}", 1, 0, "green")
    b = d.box("weights-a\n(one letter changed)", 0, 1, "yellow")
    vb = d.box(f"v2\n{m.digest(b'weights-a')}", 1, 1, "green")
    d.arrow(a, va, label="fingerprint")
    d.arrow(b, vb, label="fingerprint")
    d.note("The same bytes again stay v1.", near=va, side="b")
    d.save(OUT / "diagram-content-version.excalidraw")


if __name__ == "__main__":
    flow()
    versions()
