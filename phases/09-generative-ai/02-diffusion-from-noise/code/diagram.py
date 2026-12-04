# 레슨 09/02 도해: 노이즈를 더하고 빼는 전체 흐름과, 한 번에 건너뛰는 공식의 신호와 노이즈 비율을 Excalidraw 로 그린다
import importlib.util
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "scripts"))
from excal import Diagram  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "assets"
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)
SIG30 = np.sqrt(m.ALPHA_BARS[29])
NOISE30 = np.sqrt(1 - m.ALPHA_BARS[29])


def chain():
    d = Diagram(numbered=True)
    d.title("Add noise to train, remove it to create")
    a = d.box("Real data\nx0", 0, 0, "blue", step=1)
    b = d.box(f"Noisy x_t\nsignal {SIG30:.2f} at step 30", 1, 0, "yellow", step=2)
    c = d.box("Pure noise\nx_T", 2, 0, "red", step=3)
    e = d.box("Denoiser guesses\nthe noise", 2, 1, "purple", step=4)
    f = d.box("Remove a bit,\nrepeat", 1, 1, "green", step=5)
    g = d.box("New sample", 0, 1, "blue", step=6)
    d.arrow(a, b, label="add noise")
    d.arrow(b, c)
    d.arrow(c, e)
    d.arrow(e, f)
    d.arrow(f, g, label="after step 1")
    d.save(OUT / "diagram-noise-chain.excalidraw")


def jump():
    d = Diagram()
    d.title("One jump to any noise level")
    s = d.box(f"Signal part\nx0 times {SIG30:.2f}", 0, 0, "blue")
    n = d.box(f"Noise part\neps times {NOISE30:.2f}", 0, 2, "red")
    x = d.box("Noisy x_t", 1, 1, "yellow")
    r = d.box("Recover x0\nexactly", 2, 1, "green")
    d.arrow(s, x)
    d.arrow(n, x)
    d.arrow(x, r, label="if eps is known")
    d.note("Numbers are for step 30.", near=x, side="b")
    d.save(OUT / "diagram-noise-jump.excalidraw")


if __name__ == "__main__":
    chain()
    jump()
