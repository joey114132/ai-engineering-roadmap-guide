# 레슨 14/02 도해: SSE 로 토큰이 서버에서 화면까지 흐르는 길과, WebSocket 이 악수한 뒤 프레임을 주고받는 순서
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


def sse():
    d = Diagram(numbered=True)
    d.title("Server-Sent Events")
    a = d.box("Model makes\none token", 0, 0, "blue", step=1)
    b = d.box("Server writes\n'data: token'\n+ blank line", 1, 0, "purple", step=2)
    c = d.box("Browser buffers\nbytes until a\nblank line", 1, 1, "yellow", step=3)
    e = d.box("Screen shows\nthe token", 0, 1, "green", step=4)
    d.arrow(a, b)
    d.arrow(b, c, label="chunks")
    d.arrow(c, e)
    d.save(OUT / "diagram-sse.excalidraw")


def handshake():
    key = "dGhlIHNhbXBsZSBub25jZQ=="  # gitleaks:allow (RFC 6455 sample key)
    d = Diagram(numbered=True)
    d.title("WebSocket handshake")
    a = d.box("Client: GET with\nUpgrade and a\nrandom key", 0, 0, "blue")
    b = d.box(f"Server: 101 and\nbase64(sha1(key\n+ GUID)) = {m.accept_key(key)[:8]}...", 1, 0, "purple")
    c = d.box("Both sides now\nsend frames\nat any time", 1, 1, "green")
    d.arrow(a, b)
    d.arrow(b, c)
    d.note("Key shown is the example from RFC 6455.", 20, 360)
    d.save(OUT / "diagram-handshake.excalidraw")


if __name__ == "__main__":
    sse()
    handshake()
