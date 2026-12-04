# 레슨 13/01 도해: 색인을 짓는 흐름(군집으로 나누기)과 찾는 흐름(가까운 목록만 훑기)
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


def build():
    d = Diagram(numbered=True)
    d.title("Build the index once")
    a = d.box(f"{m.N} points", 0, 0, "blue")
    b = d.box(f"k-means\n{m.LISTS} centres", 1, 0, "purple")
    c = d.box(f"{m.LISTS} lists,\neach point in one", 2, 0, "green")
    d.arrow(a, b)
    d.arrow(b, c, label="nearest centre")
    d.save(OUT / "diagram-build.excalidraw")


def search():
    d = Diagram(numbered=True)
    d.title("Search only some lists")
    q = d.box("Query", 0, 0, "blue", step=1)
    c = d.box("Rank the\ncentres", 1, 0, "purple", step=2)
    s = d.box("Scan the\nnprobe nearest\nlists", 1, 1, "yellow", step=3)
    t = d.box(f"Top {m.K}", 0, 1, "green", step=4)
    d.arrow(q, c)
    d.arrow(c, s)
    d.arrow(s, t)
    d.note("More lists: better recall, more work.", near=s, side="r")
    d.save(OUT / "diagram-search.excalidraw")


if __name__ == "__main__":
    build()
    search()
