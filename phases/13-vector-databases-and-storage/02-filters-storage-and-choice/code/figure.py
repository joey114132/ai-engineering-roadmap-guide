# 레슨 13/02 그림: 필터 통과 비율에 따라 사후·사전 필터가 돌려주는 결과 수와, float32 대 int8 저장 용량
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
    P, T, QS = m.make_world()
    ss = [1.0, 0.5, 0.25, 0.1, 0.05, 0.02]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw={"width_ratios": [1.6, 1]})
    a1.plot(ss, [m.mean_results(m.post_filter, P, T, QS, 5, s) for s in ss], "o-", color=ORANGE, label="filter after search")
    a1.plot(ss, [m.mean_results(m.pre_filter, P, T, QS, 5, s) for s in ss], "o-", color=BLUE, label="filter before search")
    a1.set_xscale("log")
    a1.invert_xaxis()
    a1.set_xticks(ss, [f"{s:.0%}" for s in ss])
    a1.minorticks_off()
    a1.set_xlabel("share of points the filter keeps")
    a1.set_ylabel("results returned (5 asked)")
    a1.set_title("Post-filtering runs dry")
    a1.legend(loc="center right")
    V, qs = m.make_vectors()
    gb = [m.vector_bytes(10**6, 768, b) / 1e9 for b in (4, 1)]
    a2.bar(["float32", "int8"], gb, color=[ORANGE, BLUE])
    for i, g in enumerate(gb):
        a2.text(i, g + 0.05, f"{g:.2f} GB", ha="center", fontsize=13)
    a2.text(1, gb[1] + 0.45, f"recall {m.int8_recall(V, qs, 5):.3f}", ha="center", fontsize=12, color="#555555")
    a2.set_ylim(0, 3.6)
    a2.set_ylabel("memory (GB)")
    a2.set_title("1M vectors, 768 numbers each")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-filters-and-memory.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
