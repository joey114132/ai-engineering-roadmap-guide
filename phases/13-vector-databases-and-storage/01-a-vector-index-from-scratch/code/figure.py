# 레슨 13/01 그림: probe 하는 목록 수에 따른 재현율과 거리 계산 횟수를 전수 검색과 나란히 그린다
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
    P = m.make_data(m.N)
    idx, qs = m.build(P, m.LISTS), m.make_queries()
    ns = list(range(1, m.LISTS + 1))
    res = [m.evaluate(idx, P, qs, m.K, n) for n in ns]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.6))
    a1.plot(ns, [r for r, _ in res], "o-", color=BLUE)
    a1.set_ylim(0.8, 1.02)
    a1.set_xlabel("lists probed (nprobe)")
    a1.set_ylabel(f"recall at {m.K}")
    a1.set_title("Two or three lists are enough here")
    a2.plot(ns, [o for _, o in res], "o-", color=ORANGE, label="index")
    a2.axhline(m.N, color=GREY, ls="--", lw=1.6)
    a2.text(1.2, m.N - 55, f"brute force: {m.N}", color=GREY, fontsize=12)
    a2.set_xlabel("lists probed (nprobe)")
    a2.set_ylabel("distance checks per query")
    a2.set_title("Work grows with every list probed")
    a2.set_ylim(0, m.N * 1.08)
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-recall-and-work.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
