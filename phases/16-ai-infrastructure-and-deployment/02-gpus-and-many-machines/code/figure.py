# 레슨 16/02 그림: 워커 수에 따른 단계 시간의 계산과 통신 몫, 이상적인 속도 향상 대비 실제 속도 향상을 그린다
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
    ks = [1, 2, 4, 8, 16]
    comp = [m.BATCH * m.T_EX / k for k in ks]
    comm = [m.step_time(k) - c for k, c in zip(ks, comp)]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5.4))
    xs = range(len(ks))
    ax1.bar(xs, comp, color=BLUE, label="compute")
    ax1.bar(xs, comm, bottom=comp, color=ORANGE, label="communicate")
    ax1.set_xticks(list(xs), [str(k) for k in ks])
    ax1.set_xlabel("GPUs")
    ax1.set_ylabel("time per step (ms)")
    ax1.set_title("Communication takes over as GPUs are added")
    ax1.legend(frameon=False, fontsize=11)
    ax2.plot(ks, ks, color=GREY, ls="--", lw=1.6, label="ideal")
    ax2.plot(ks, [m.speedup(k) for k in ks], color=BLUE, lw=2.6, marker="o", label="this model")
    ax2.set_xlabel("GPUs")
    ax2.set_ylabel("speedup over one GPU")
    ax2.set_title("16 GPUs give a speedup of 2.8")
    ax2.legend(frameon=False, fontsize=11)
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-speedup.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
