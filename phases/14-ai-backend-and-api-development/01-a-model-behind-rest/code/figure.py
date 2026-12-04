# 레슨 14/01 그림: 시험 요청 아홉 개가 받은 상태 코드의 개수를 성공과 클라이언트 잘못으로 나누어 그린다
import collections
import importlib.util
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)
GREEN, ORANGE = "#009E73", "#D55E00"
NAMES = {200: "200 OK", 201: "201 Created", 400: "400 Bad JSON", 404: "404 Not found", 405: "405 Wrong method", 422: "422 Bad fields"}


def main():
    api = m.Api()
    count = collections.Counter(api.handle(*r)[0] for r in m.DEMO)
    codes = sorted(count, reverse=True)
    fig, ax = plt.subplots(figsize=(8, 4.6))
    ax.barh([NAMES[c] for c in codes], [count[c] for c in codes], color=[GREEN if c < 300 else ORANGE for c in codes])
    for i, c in enumerate(codes):
        ax.text(count[c] + 0.05, i, str(count[c]), va="center", fontsize=13)
    ax.set_xlim(0, max(count.values()) + 0.7)
    ax.set_xticks(range(0, max(count.values()) + 1))
    ax.set_xlabel(f"requests out of {len(m.DEMO)}")
    ax.set_title(f"{sum(v for c, v in count.items() if c < 300)} worked, {sum(v for c, v in count.items() if c >= 400)} told the caller what to fix")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-status-counts.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
