# 레슨 09/02: 디퓨전의 앞과정(노이즈 더하기)과 뒷과정(노이즈 빼기)을 두 점짜리 장난감 데이터로 numpy 로 만든다
import numpy as np

T = 60
BETAS = np.linspace(1e-3, 0.15, T)  # noise added at each step
ALPHA_BARS = np.cumprod(1 - BETAS)  # how much of the original signal is left after each step
MODE = 2.0  # toy data: half the points sit at +2, half at -2


def make_data(n: int, seed: int = 0) -> np.ndarray:
    return MODE * np.random.default_rng(seed).choice([-1.0, 1.0], n)


def q_sample(x0, t: int, eps):
    """Jump straight to step t (0-based): keep some signal, add some noise."""
    return np.sqrt(ALPHA_BARS[t]) * x0 + np.sqrt(1 - ALPHA_BARS[t]) * eps


def x0_from_eps(xt, t: int, eps):
    """Undo the jump when the noise eps is known."""
    return (xt - np.sqrt(1 - ALPHA_BARS[t]) * eps) / np.sqrt(ALPHA_BARS[t])


def oracle_eps(xt, t: int):
    """The exact noise guess for two-point data. A real model learns this guess with a neural network."""
    ab = ALPHA_BARS[t]
    x0_guess = MODE * np.tanh(MODE * np.sqrt(ab) * xt / (1 - ab))  # average original given xt
    return (xt - np.sqrt(ab) * x0_guess) / np.sqrt(1 - ab)


def reverse_step(xt, t: int, rng):
    """Remove one step of noise using the noise guess, then add the small fresh randomness the true reverse has."""
    b, ab = BETAS[t], ALPHA_BARS[t]
    mean = (xt - b / np.sqrt(1 - ab) * oracle_eps(xt, t)) / np.sqrt(1 - b)
    if t == 0:
        return mean
    var = b * (1 - ALPHA_BARS[t - 1]) / (1 - ab)
    return mean + np.sqrt(var) * rng.normal(size=np.shape(xt))


def sample(n: int, seed: int = 0) -> np.ndarray:
    """Start from pure noise and denoise T times. Row 0 is the noise, the last row the finished samples."""
    rng = np.random.default_rng(seed)
    x = rng.normal(size=n)
    path = [x]
    for t in range(T - 1, -1, -1):
        x = reverse_step(x, t, rng)
        path.append(x)
    return np.array(path)


if __name__ == "__main__":
    print("signal left after step 1, 30, 60:", [round(float(np.sqrt(ALPHA_BARS[t])), 3) for t in (0, 29, 59)])
    end = sample(2000)[-1]
    print("samples: mean |x| =", round(float(np.abs(end).mean()), 3), " share above zero =", round(float((end > 0).mean()), 3))
