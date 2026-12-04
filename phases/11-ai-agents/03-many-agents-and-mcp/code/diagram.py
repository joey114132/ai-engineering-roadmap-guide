# 레슨 11/03 도해: 작성자와 검토자가 세 라운드 안에 합의하는 흐름과, 에이전트가 MCP 서버에 묻고 받는 메시지 세 종류를 그린다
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


def duo():
    r = m.refine(m.TASK, m.scripted_writer)
    d = Diagram(numbered=True)
    d.title("Writer and critic")
    w = d.box("Writer\ndrafts a note", 0, 0, "blue")
    c = d.box(f"Critic\nround 1 finds {len(r['history'][0]['problems'])} problems", 1, 0, "yellow")
    f = d.box(f"Writer fixes it\nround {r['rounds']} passes", 1, 1, "green")
    d.arrow(w, c, label="draft")
    d.arrow(c, f, label="feedback")
    d.note("A hard cap of 3 rounds ends a loop that never agrees.", near=w, side="b")
    d.save(OUT / "diagram-writer-critic.excalidraw")


def mcp():
    t = m.handle({"jsonrpc": "2.0", "id": 1, "method": "tools/list"})["result"]["tools"]
    d = Diagram()
    d.title("An agent talks to an MCP server")
    a = d.box("Agent\n(client)", 0, 0, "blue")
    s = d.box(f"MCP server\n{len(t)} tools", 1, 0, "green")
    x = d.box("Tool runs\nfind_fact", 2, 0, "yellow")
    d.arrow(a, s, label="tools/list")
    d.arrow(s, x, label="tools/call")
    d.note("A failed tool comes back as isError true. A bad method is a protocol error.", near=s, side="b")
    d.save(OUT / "diagram-mcp.excalidraw")


if __name__ == "__main__":
    duo()
    mcp()
