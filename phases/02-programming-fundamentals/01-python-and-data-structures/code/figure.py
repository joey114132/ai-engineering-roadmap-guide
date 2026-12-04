# 레슨 02/01 그림: 항목 수가 늘 때 리스트 탐색 단계는 함께 늘고 dict 조회는 한 번으로 그대로인 것을 PNG 한 장으로 만든다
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
    sizes = [10, 30, 100, 300, 1000, 3000, 10000]
    scan = [m.scan_steps([(f"w{i}", i) for i in range(n)], f"w{n - 1}") for n in sizes]  # worst case: the last item
    fig, ax = plt.subplots(figsize=(10, 5.4))
    ax.loglog(sizes, scan, "o-", color=ORANGE, lw=2.6, label="list scan: steps")
    ax.loglog(sizes, [1] * len(sizes), "o-", color=BLUE, lw=2.6, label="dict lookup: 1 step")
    ax.set_xlabel("number of items stored")
    ax.set_ylabel("steps to find one item")
    ax.set_title("A list search grows with the data, a dict lookup does not")
    ax.legend()
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-list-vs-dict.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
