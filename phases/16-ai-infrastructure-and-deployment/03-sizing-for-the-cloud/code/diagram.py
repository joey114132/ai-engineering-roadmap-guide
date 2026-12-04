# 레슨 16/03 도해: 자동 확장이 지난 시간 요청량을 보고 인스턴스 수를 정하는 흐름과, 예약 기본분 위에 필요할 때 켜는 인스턴스를 쌓는 구조를 Excalidraw 로 그린다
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


def scaler():
    d = Diagram(numbered=True)
    d.title("An autoscaler is always one hour behind")
    a = d.box("Last hour's load\nmeasured", 0, 0, "yellow")
    b = d.box("Add 20% headroom,\ndivide by 50", 1, 0, "purple")
    c = d.box("Start or stop\ninstances", 2, 0, "blue")
    e = d.box("This hour's\ncapacity", 2, 1, "green")
    d.arrow(a, b, label="read")
    d.arrow(b, c, label="count")
    d.arrow(c, e, label="ready")
    d.note("A jump in load is missed once.", near=e, side="b")
    d.save(OUT / "diagram-autoscaler.excalidraw")


def stack():
    d = Diagram()
    d.title("Pay less for what never stops")
    d.box(f"On demand\n{m.ON_DEMAND:.1f} per hour,\nonly for the peak", 0, 0, "yellow")
    d.box(f"Reserved\n{m.RESERVED:.1f} per hour,\n{m.need(100)} always-on instances", 0, 1, "green")
    d.note("Reserve only what is busy over 60% of the day.", 0, 2)
    d.save(OUT / "diagram-reserved-plus-burst.excalidraw")


if __name__ == "__main__":
    scaler()
    stack()
