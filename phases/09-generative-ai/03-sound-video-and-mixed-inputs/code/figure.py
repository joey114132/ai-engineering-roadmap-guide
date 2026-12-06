# 레슨 09/03 그림: 두 음이 섞인 소리의 스펙트로그램과, 같은 영상을 두 방식으로 나눴을 때 토큰 수와 attention 쌍 수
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
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 5))
    wave = np.concatenate([m.tone([440.0], 0.5), m.tone([1500.0], 0.5)])
    spec = m.spectrogram(wave)
    hz = [m.bin_hz(k) for k in range(spec.shape[1])]
    a1.imshow(spec.T, origin="lower", aspect="auto", cmap="viridis", extent=[0, 1.0, hz[0], hz[-1]])
    a1.set_ylim(0, 2000)
    a1.set_xlabel("time (seconds)")
    a1.set_ylabel("frequency (Hz)")
    a1.set_title("A spectrogram shows pitch over time")
    names = ["one patch\nper frame", "one patch per\n2 frames"]
    toks = [m.video_tokens(16, 64, 64, 16, tp) for tp in (1, 2)]
    pairs = [m.attention_pairs(n) for n in toks]
    x = np.arange(2)
    a2.bar(x - 0.2, [100 * n / toks[0] for n in toks], 0.4, color=BLUE, label="tokens")
    a2.bar(x + 0.2, [100 * p / pairs[0] for p in pairs], 0.4, color=ORANGE, label="attention pairs")
    a2.set_xticks(x, names)
    a2.set_ylabel("percent of the one-patch-per-frame cost")
    a2.legend()
    a2.set_title("Sharing time halves tokens, quarters the work", fontsize=15)
    fig.tight_layout()
    out = HERE.parent / "assets" / "fig-spectrogram-and-tokens.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=100)
    print(out, toks, pairs)


if __name__ == "__main__":
    main()
