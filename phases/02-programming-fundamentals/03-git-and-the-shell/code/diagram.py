# 레슨 02/03 도해: 작업 폴더에서 저장소까지 가는 git 의 세 자리와 셸 파이프가 작은 도구를 잇는 흐름을 Excalidraw 로 그린다
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "scripts"))
from excal import Diagram  # noqa: E402

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"


def places():
    d = Diagram(numbered=True)
    d.title("Where a change travels in git")
    a = d.box("Working folder\nyou edit files", 0, 0, "yellow", step=1)
    b = d.box("Staging\nwhat goes next", 1, 0, "purple", step=2)
    c = d.box("Repository\nsealed commit", 2, 0, "green", step=3)
    d.arrow(a, b, label="git add")
    d.arrow(b, c, label="git commit")
    d.note("A commit holds a snapshot and its parent's id.", near=c, side="b")
    d.save(OUT / "diagram-git-places.excalidraw")


def pipe():
    d = Diagram(numbered=True)
    d.title("Small tools, joined by pipes")
    a = d.box("grep ERROR\nkeep matching lines", 0, 0, "blue", step=1)
    b = d.box("sort\nput equal lines together", 1, 0, "purple", step=2)
    c = d.box("uniq -c\ncount each kind", 2, 0, "green", step=3)
    d.arrow(a, b, label="text")
    d.arrow(b, c, label="text")
    d.note("Each tool reads the previous one's text.", near=b, side="b")
    d.save(OUT / "diagram-shell-pipe.excalidraw")


if __name__ == "__main__":
    places()
    pipe()
