# 레슨 04/03 도해: ETL 과 ELT 순서 비교, 그리고 팩트 테이블과 차원 테이블이 이어지는 별 모양을 그린다
import importlib.util
import pathlib
import sqlite3
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "scripts"))
from excal import Diagram  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "assets"
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def etl_elt():
    d = Diagram()
    d.title("ETL and ELT")
    a = d.box("ETL: pull\nthe file", 0, 0, "blue")
    b = d.box("Reshape in\nPython", 1, 0, "purple")
    c = d.box("Load the\nresult", 2, 0, "green")
    x = d.box("ELT: pull\nthe file", 0, 1, "blue")
    y = d.box("Load raw\nas it is", 1, 1, "yellow")
    z = d.box("Reshape with\nSQL", 2, 1, "purple")
    for u, v in ((a, b), (b, c), (x, y), (y, z)):
        d.arrow(u, v)
    d.note("The raw copy lets you fix the SQL and rerun.", near=y, side="b")
    d.save(OUT / "diagram-etl-vs-elt.excalidraw")


def star():
    con = sqlite3.connect(":memory:")
    r = m.run_pipeline(con, m.RAW_CSV, "b1")
    d = Diagram()
    d.title("A small warehouse")
    raw = d.box(f"raw_events\n{r['raw']} rows", 0, 0, "gray")
    day = d.box(f"daily_spend\n{r['daily']} rows", 1, 0, "purple")
    fact = d.box("fact_spend\ntotals", 2, 0, "green")
    dim = d.box("dim_user\nnames", 2, 1, "blue")
    d.arrow(raw, day, label="SQL")
    d.arrow(day, fact)
    d.arrow(dim, fact, label="user_id")
    d.note("Join the two to get spend per user.", near=fact, side="b")
    d.save(OUT / "diagram-warehouse-star.excalidraw")


if __name__ == "__main__":
    etl_elt()
    star()
