# 레슨 05/02 도해: k-means 의 배정과 이동 순환, 그리고 PCA 가 납작한 구름을 두 방향으로 줄이는 흐름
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


def kmeans_loop():
    X, _ = m.make_groups()
    d = Diagram()
    d.title("The k-means loop")
    a = d.box("Drop k centres\nat random", 0, 0, "blue", step=1)
    b = d.box("Give each point\nits nearest centre", 1, 0, "yellow", step=2)
    c = d.box("Move each centre\nto its group mean", 2, 0, "purple", step=3)
    k = d.box("Centres still\nmoving?", 1, 1, "red", shape="diamond", step=4)
    d.arrow(a, b)
    d.arrow(b, c)
    d.arrow(c, k)
    d.arrow(k, b, label="yes")
    done = d.box("Stop: the\ngroups are found", 0, 1, "green", step=5)
    d.arrow(k, done, label="no")
    d.save(OUT / "diagram-kmeans-loop.excalidraw")


def pca_flow():
    Z = m.make_plane()
    _, ratio = m.pca(Z, 3)
    d = Diagram()
    d.title("PCA squeezes a flat cloud")
    a = d.box("3 numbers\nper row", 0, 0, "blue")
    b = d.box("Find the\nlongest directions", 1, 0, "purple")
    c = d.box(f"Keep 2\n{ratio[:2].sum():.1%} of spread", 2, 0, "green")
    d.arrow(a, b)
    d.arrow(b, c)
    d.save(OUT / "diagram-pca-flow.excalidraw")


if __name__ == "__main__":
    kmeans_loop()
    pca_flow()
