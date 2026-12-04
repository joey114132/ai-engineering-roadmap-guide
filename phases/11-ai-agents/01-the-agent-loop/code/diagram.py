# 레슨 11/01 도해: 에이전트 루프(모델이 도구를 부르고 결과를 되받는 순환)와 함수에서 스키마가 만들어지는 과정을 그린다
import importlib.util
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "scripts"))
from excal import Diagram  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "assets"
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def loop():
    log = []
    r = m.run(m.TASK, m.scripted_model, log=log)
    d = Diagram(numbered=True)
    d.title("The agent loop")
    t = d.box("Task", 0, 1, "gray")
    mo = d.box("Model\npicks a tool\nor answers", 1, 1, "blue")
    to = d.box(f"Tool runs\n{log[0]['observation']}", 2, 0, "yellow")
    a = d.box(f"Final answer\nafter {r['steps']} steps", 2, 2, "green")
    d.arrow(t, mo)
    d.arrow(mo, to, label="call")
    d.arrow(to, mo, label="result")
    d.arrow(mo, a, label="done")
    d.note("A step limit stops a model that never says done.", near=t, side="b")
    d.save(OUT / "diagram-agent-loop.excalidraw")


def schema():
    s = m.schema(m.weather)
    d = Diagram()
    d.title("From a function to a tool schema")
    f = d.box("Python function\nweather(city, celsius=False)", 0, 0, "gray")
    j = d.box(f"Schema the model sees\nrequired: {', '.join(s['parameters']['required'])}\ntypes: string, boolean", 1, 0, "blue")
    c = d.box("Call is checked\nbefore it runs", 2, 0, "green")
    d.arrow(f, j, label="inspect")
    d.arrow(j, c, label="validate")
    d.note("A bad call returns an error the model can read.", near=c, side="b")
    d.save(OUT / "diagram-tool-schema.excalidraw")


if __name__ == "__main__":
    loop()
    schema()
