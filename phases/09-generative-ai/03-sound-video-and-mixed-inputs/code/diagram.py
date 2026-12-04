# 레슨 09/03 도해: 글, 소리, 이미지, 영상이 모두 토큰 줄이 되어 한 모델로 들어가는 흐름과 영상 토큰 셈을 Excalidraw 로 그린다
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


def sequence():
    d = Diagram()
    d.title("Everything becomes one row of tokens")
    t = d.box("Text\nwords to tokens", 0, 0, "blue")
    a = d.box(f"Sound\n{m.frames_per_second()} slices per second", 0, 1, "purple")
    i = d.box(f"Image\n{m.image_tokens(64, 64, 16)} patches", 0, 2, "yellow")
    s = d.box("One sequence\nof tokens", 1, 1, "green")
    mo = d.box("One model", 2, 1, "red")
    for x in (t, a, i):
        d.arrow(x, s)
    d.arrow(s, mo)
    d.note(f"12 text tokens plus 2 images of 16 patches make {m.mixed_length(12, 2, 16)} tokens.", near=mo, side="b")
    d.save(OUT / "diagram-one-sequence.excalidraw")


def video():
    d = Diagram(numbered=True)
    d.title("Counting video tokens")
    f = d.box("16 frames\n64 by 64", 0, 0, "blue", step=1)
    p = d.box("Cut into\n16 by 16 patches", 1, 0, "purple", step=2)
    a = d.box(f"One patch per frame\n{m.video_tokens(16, 64, 64, 16, 1)} tokens", 1, 1, "red", step=3)
    b = d.box(f"One patch per 2 frames\n{m.video_tokens(16, 64, 64, 16, 2)} tokens", 2, 1, "green", step=4)
    d.arrow(f, p)
    d.arrow(p, a)
    d.arrow(a, b, label="share time")
    d.note("Half the tokens means a quarter of the attention pairs.", near=b, side="b")
    d.save(OUT / "diagram-video-tokens.excalidraw")


if __name__ == "__main__":
    sequence()
    video()
