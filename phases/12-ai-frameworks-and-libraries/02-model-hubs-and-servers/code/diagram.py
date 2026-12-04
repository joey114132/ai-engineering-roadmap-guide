# 레슨 12/02 도해: 허브에서 고정된 커밋으로 파일을 받는 흐름과, 서버가 슬롯과 KV 블록을 나눠 주는 흐름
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


def hub():
    h = m.Hub()
    cid = h.push("demo/tiny", {"weights": "v1", "tokenizer": "t1"})
    d = Diagram(numbered=True)
    d.title("Pulling a model from a hub")
    a = d.box("Branch name\nmain (can move)", 0, 0, "yellow")
    b = d.box(f"Commit id\n{cid} (fixed)", 1, 0, "green")
    c = d.box("Files\nweights, tokenizer", 2, 0, "blue")
    d.arrow(a, b, label="resolves to")
    d.arrow(b, c, label="downloads")
    d.note("Pin the commit id to get the same files every time.", near=b, side="b")
    d.save(OUT / "diagram-hub.excalidraw")


def server():
    d = Diagram()
    d.title("What a model server adds")
    q = d.box(f"{len(m.L)} waiting\nrequests", 0, 0.5, "blue")
    s = d.box("Scheduler\nrefills any free slot", 1, 0.5, "purple")
    g = d.box(f"{m.SLOTS} GPU slots\nbusy {m.busy(m.L, m.continuous(m.L, m.SLOTS), m.SLOTS):.0%}", 2, 0, "green")
    k = d.box(f"KV blocks\n{m.kv_slots(m.L, 2)} slots, not {m.kv_slots(m.L, 2, reserve=8)}", 2, 1, "yellow")
    d.arrow(q, s)
    d.arrow(s, g, label="each step")
    d.arrow(s, k, label="small blocks")
    d.save(OUT / "diagram-server.excalidraw")


if __name__ == "__main__":
    hub()
    server()
