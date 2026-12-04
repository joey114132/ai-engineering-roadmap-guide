# 레슨 18/01 그림: 턴마다 모델에 보낸 글자 수와 한도를 막대로 그리고 이름이 창을 벗어난 턴부터 색을 바꾼다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)
BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "#555555"


def main():
    rows = m.run_demo(pin=False)
    seen = [r["kept"] == 2 * r["turn"] - 1 for r in rows]  # the whole history, name included, fits the window
    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars = ax.bar([f"turn {r['turn']}" for r in rows], [r["chars_in"] for r in rows], color=[BLUE if s else ORANGE for s in seen])
    ax.bar_label(bars, fontsize=13)
    ax.axhline(m.MAX_CHARS, color=GREY, ls="--", lw=1.5)
    ax.text(5.45, m.MAX_CHARS + 2, f"limit {m.MAX_CHARS}", ha="right", color=GREY, fontsize=12)
    ax.set_ylim(0, m.MAX_CHARS + 18)
    ax.set_ylabel("characters sent to the model")
    ax.set_title("Orange turns no longer see 'my name is Mina'", color=GREY)
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-history-window.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
