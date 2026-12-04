# 레슨 03/03 도해: 요청이 검사와 모델을 지나 200 또는 422 로 돌아가는 길과 한 번 학습해 저장하고 여러 번 쓰는 흐름을 Excalidraw 로 그린다
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "scripts"))
from excal import Diagram  # noqa: E402

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"


def request_path():
    d = Diagram(numbered=True)
    d.title("One request, start to finish")
    a = d.box("Client sends\nJSON", 0, 0, "blue", step=1)
    b = d.box("Check the\ninput fields", 1, 0, "purple", step=2)
    c = d.box("Model gives\na probability", 2, 0, "yellow", step=3)
    e = d.box("Reply 200\nwith the answer", 3, 0, "green", step=4)
    f = d.box("Reply 422\nwith the problem", 1, 1, "red", step=5)
    d.arrow(a, b)
    d.arrow(b, c, label="valid")
    d.arrow(c, e)
    d.arrow(b, f, label="invalid")
    d.note("Bad input never reaches the model.", near=f, side="r")
    d.save(OUT / "diagram-request-path.excalidraw")


def train_once():
    d = Diagram(numbered=True)
    d.title("Train once, serve many times")
    a = d.box("Labelled\nexamples", 0, 0, "blue", step=1)
    b = d.box("train()\nfits weights", 1, 0, "purple", step=2)
    c = d.box("model.json\nweights and bias", 2, 0, "yellow", step=3)
    e = d.box("Server loads it\nonce at start", 2, 1, "green", step=4)
    d.arrow(a, b)
    d.arrow(b, c, label="save")
    d.arrow(c, e, label="load")
    d.note("Requests only read the weights.", near=e, side="l")
    d.save(OUT / "diagram-train-once.excalidraw")


if __name__ == "__main__":
    request_path()
    train_once()
