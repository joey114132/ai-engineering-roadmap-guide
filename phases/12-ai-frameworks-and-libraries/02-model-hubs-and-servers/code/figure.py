# 레슨 12/02 그림: 답마다 끝나는 단계(정적 대 연속)와 KV 메모리 슬롯(통째 예약 대 블록)을 비교한다
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)
BLUE, ORANGE = "#0072B2", "#D55E00"


def main():
    s, c = m.static(m.L, m.SLOTS), m.continuous(m.L, m.SLOTS)
    x = np.arange(len(m.L))
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw={"width_ratios": [2.2, 1]})
    a1.bar(x - 0.2, [s[i][2] for i in x], 0.4, color=ORANGE, label=f"static, all done at {m.total(s)}")
    a1.bar(x + 0.2, [c[i][2] for i in x], 0.4, color=BLUE, label=f"continuous, all done at {m.total(c)}")
    a1.set_xticks(x, [f"{n} tok" for n in m.L])
    a1.set_xlabel("reply length")
    a1.set_ylabel("step when the reply leaves")
    a1.set_title("Short replies stop waiting")
    a1.legend()
    res, paged = m.kv_slots(m.L, 2, reserve=8), m.kv_slots(m.L, 2)
    a2.bar(["reserve\nthe max", "paged\nblocks"], [res, paged], color=[ORANGE, BLUE])
    a2.axhline(sum(m.L), color="#555555", ls="--", lw=1.4)
    a2.text(0.5, sum(m.L) + 2.5, f"{sum(m.L)} tokens used", ha="center", fontsize=12, color="#333333", bbox=dict(fc="white", ec="none", pad=1.5))
    a2.set_ylabel("KV-cache token slots")
    a2.set_title("Memory held")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-latency-and-memory.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
