# 레슨 06/04 그림: 파이썬 반복문 행렬 곱과 벡터화된 행렬 곱의 실행 시간을 행렬 크기별로 비교한다
import importlib.util
import pathlib
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("lesson_main", HERE / "main.py")
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def best(f, reps=3):
    out = []
    for _ in range(reps):
        t = time.perf_counter()
        f()
        out.append(time.perf_counter() - t)
    return min(out)


def main():
    rng = np.random.default_rng(0)
    sizes = [8, 16, 32, 64]
    loop, vec = [], []
    for n in sizes:
        A, B = rng.normal(size=(n, n)), rng.normal(size=(n, n))
        loop.append(best(lambda: m.matmul_loop(A, B)) * 1000)
        vec.append(best(lambda: A @ B, reps=20) * 1000)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(sizes, loop, "o-", color="#D55E00", lw=2.2, label="Python loop")
    ax.plot(sizes, vec, "o-", color="#0072B2", lw=2.2, label="one vectorised call")
    ax.set_yscale("log")
    ax.set_xscale("log", base=2)
    ax.set_xticks(sizes)
    ax.set_xticklabels(sizes)
    ax.set_xlabel("matrix size n (n by n times n by n)")
    ax.set_ylabel("time in milliseconds (log scale)")
    ax.set_title("Doing the dot products together is far faster")
    ax.legend()
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-loop-vs-vector.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out, [f"{a / b:.0f}x" for a, b in zip(loop, vec)])


if __name__ == "__main__":
    main()
