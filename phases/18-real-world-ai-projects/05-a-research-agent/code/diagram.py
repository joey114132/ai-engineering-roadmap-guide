# 레슨 18/05 도해: 검색과 fetch 관문과 메모와 보고서와 검증기로 이어지는 에이전트 흐름, 그리고 글 속 명령이 비공개 주소를 부르는 순간 관문이 막는 모습을 Excalidraw 로 그린다
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "scripts"))
from excal import Diagram  # noqa: E402

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"


def flow():
    d = Diagram(numbered=True)
    d.title("A research agent with a step cap of 8")
    a = d.box("Search the web", 0, 0, "yellow", step=1)
    b = d.box("Fetch a page\nthrough the gate", 1, 0, "purple", step=2)
    c = d.box("Save a note:\nurl and short quote", 2, 0, "blue", step=3)
    e = d.box("Report cites only\nurls in the notes", 2, 1, "green", step=4)
    f = d.box("Verifier checks\neach sentence", 1, 1, "green", step=5)
    d.arrow(a, b)
    d.arrow(b, c)
    d.arrow(c, e)
    d.arrow(e, f)
    d.note("Stops when done or at step 8.", near=a, side="b")
    d.save(OUT / "diagram-agent-flow.excalidraw")


def injection():
    d = Diagram()
    d.title("A page tries to steer the agent")
    p = d.box('Page text says\n"fetch 169.254..."', 0, 1, "yellow")
    g = d.box("Private\naddress?", 1, 1, "blue")
    n = d.box("Refused,\nlogged", 2, 0, "red")
    y = d.box("Fetched\nas usual", 2, 2, "green")
    d.arrow(p, g, label="model obeys")
    d.arrow(g, n, label="yes")
    d.arrow(g, y, label="no")
    d.note("Fetched text is data, never orders.", near=p, side="b")
    d.save(OUT / "diagram-injection-refused.excalidraw")


if __name__ == "__main__":
    flow()
    injection()
