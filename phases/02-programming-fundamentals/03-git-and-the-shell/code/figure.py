# 레슨 02/03 그림: 파일의 글자 하나만 바꿔도 해시의 160 비트 중 대략 절반이 달라지는 것을 스무 번의 수정으로 PNG 한 장에 그린다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)
BLUE, ORANGE = "#0072B2", "#D55E00"


def main():
    text = "learning_rate = 0.1\nepochs = 20\nmodel = small\n"
    base = m.blob_id(text.encode())
    diffs = [m.bits_differ(base, m.blob_id((text[:i] + "#" + text[i + 1:]).encode())) for i in range(20)]
    fig, ax = plt.subplots(figsize=(10, 5.4))
    ax.bar(range(1, 21), diffs, color=BLUE)
    mean = sum(diffs) / len(diffs)
    ax.axhline(80, color=ORANGE, ls="--", lw=2, label="half of 160 bits")
    ax.set_ylim(0, 120)
    ax.set_xticks(range(1, 21))
    ax.set_xlabel("which character was replaced (1 to 20)")
    ax.set_ylabel("hash bits that changed (of 160)")
    ax.set_title(f"One changed character flips {mean:.0f} of 160 hash bits on average")
    ax.legend()
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-hash-bits.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out, round(mean, 1))


if __name__ == "__main__":
    main()
