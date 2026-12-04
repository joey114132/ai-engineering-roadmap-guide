# 레슨 14/03 도해: API 키를 확인해 401·403·200 을 가르는 순서와, 요청이 작업을 큐에 넣고 바로 답한 뒤 작업자가 임대로 가져가는 흐름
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


def keys():
    d = Diagram()
    d.title("Which status code for a key?")
    p = d.box("Key sent and\nits hash known?", 0, 0, "gray", shape="diamond")
    n = d.box("401", 1, 0, "red")
    q = d.box("Scope allows\nthis method?", 0, 1, "gray", shape="diamond")
    o = d.box("403", 1, 1, "red")
    k = d.box("200", 0, 2, "green")
    d.arrow(p, n, label="no")
    d.arrow(p, q, label="yes")
    d.arrow(q, o, label="no")
    d.arrow(q, k, label="yes")
    d.save(OUT / "diagram-keys.excalidraw")


def queue():
    d = Diagram()
    d.title("Answer now, work later")
    a = d.box("Request arrives", 0, 0, "blue")
    b = d.box("Job row saved\nin the database", 1, 0, "purple")
    c = d.box("Reply at once:\njob accepted", 0, 1, "green")
    w = d.box(f"Worker claims it\nwith a {5:g} s lease", 2, 0, "yellow")
    f = d.box("Finished,\nor lease runs out\nand it is retried", 2, 1, "yellow")
    d.arrow(a, b)
    d.arrow(a, c)
    d.arrow(b, w)
    d.arrow(w, f)
    d.note(f"After {m.MAX_TRIES} tries a job is marked dead.", 40, 330)
    d.save(OUT / "diagram-queue.excalidraw")


if __name__ == "__main__":
    keys()
    queue()
