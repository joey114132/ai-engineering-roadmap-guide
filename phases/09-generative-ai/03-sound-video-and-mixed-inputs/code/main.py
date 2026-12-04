# 레슨 09/03: 소리, 영상, 글을 전부 "숫자 조각의 줄"로 바꾸는 셈을 numpy 로 만든다
import numpy as np

RATE = 8000  # audio samples per second in this toy
WIN, HOP = 256, 128  # spectrogram window and step, in samples


def n_samples(seconds: float, rate: int) -> int:
    return int(seconds * rate)


def tone(freqs: list[float], seconds: float) -> np.ndarray:
    t = np.arange(n_samples(seconds, RATE)) / RATE
    return sum(np.sin(2 * np.pi * f * t) for f in freqs) / len(freqs)


def spectrogram(wave: np.ndarray) -> np.ndarray:
    """Rows are time slices, columns are frequency bins: how strong each pitch is in each short window."""
    window = np.hanning(WIN)
    n = 1 + (len(wave) - WIN) // HOP
    return np.array([np.abs(np.fft.rfft(window * wave[i * HOP:i * HOP + WIN])) for i in range(n)])


def bin_hz(k: int) -> float:
    return k * RATE / WIN


def frames_per_second() -> int:
    return 1 + (RATE - WIN) // HOP


def patchify(img: np.ndarray, p: int) -> np.ndarray:
    """Cut an image into p-by-p patches and flatten each one into a row of numbers."""
    h, w, c = img.shape
    return img.reshape(h // p, p, w // p, p, c).transpose(0, 2, 1, 3, 4).reshape(-1, p * p * c)


def unpatchify(patches: np.ndarray, h: int, w: int, p: int) -> np.ndarray:
    c = patches.shape[1] // (p * p)
    return patches.reshape(h // p, w // p, p, p, c).transpose(0, 2, 1, 3, 4).reshape(h, w, c)


def image_tokens(h: int, w: int, p: int) -> int:
    return (h // p) * (w // p)


def video_tokens(frames: int, h: int, w: int, p: int, tp: int) -> int:
    """Patches that also span tp frames in time, so fewer tokens than one image per frame."""
    return (frames // tp) * image_tokens(h, w, p)


def mixed_length(text: int, images: int, img_tokens: int) -> int:
    return text + images * img_tokens


def attention_pairs(n: int) -> int:
    """Every token looks at every token, so the work grows with the square of the sequence length."""
    return n * n


if __name__ == "__main__":
    s = spectrogram(tone([440.0, 1500.0], 1.0))
    top = sorted(np.argsort(s.mean(axis=0))[-2:])
    print("spectrogram", s.shape, "peaks at", [bin_hz(int(k)) for k in top], "Hz")
    print("video tokens:", video_tokens(16, 64, 64, 16, 2), "vs per-frame", video_tokens(16, 64, 64, 16, 1))
    n = mixed_length(12, 2, 16)
    print("mixed length", n, "attention pairs", attention_pairs(n))
