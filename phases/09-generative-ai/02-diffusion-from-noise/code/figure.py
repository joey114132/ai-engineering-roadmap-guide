# 레슨 09/02 그림: 단계에 따라 신호와 노이즈 비율이 어떻게 바뀌는지와, 샘플링 전후 분포를 PNG 한 장으로 만든다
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
BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "#555555"


def main():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 5))
    steps = np.arange(1, m.T + 1)
    a1.plot(steps, np.sqrt(m.ALPHA_BARS), color=BLUE, lw=2.8, label="signal kept")
    a1.plot(steps, np.sqrt(1 - m.ALPHA_BARS), color=ORANGE, lw=2.8, label="noise added")
    a1.set_xlabel("noising step")
    a1.set_ylabel("weight in the noisy value")
    a1.set_title("The signal fades as noise takes over")
    a1.legend()
    path = m.sample(4000, seed=0)
    bins = np.linspace(-4.5, 4.5, 60)
    a2.hist(path[0], bins, color=GREY, alpha=0.6, label="start: pure noise")
    a2.hist(path[-1], bins, color=BLUE, alpha=0.85, label="after 60 denoising steps")
    a2.set_xlabel("value")
    a2.set_ylabel("number of samples")
    a2.set_title("Denoising pulls noise onto two points")
    a2.set_ylim(0, 2600)
    a2.legend(loc="upper center")
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-signal-and-samples.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
