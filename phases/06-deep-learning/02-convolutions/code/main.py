# 레슨 06/02: numpy 로 만든 합성곱 - 커널을 밀며 곱해 더하기, 풀링, 예시로 커널 배우기
import numpy as np

IMG = np.zeros((8, 8))
IMG[2:6, 2:6] = 1.0                                   # a bright 4 by 4 square on a dark 8 by 8 image
V = np.array([[-1, 0, 1]] * 3, float)                 # vertical-edge detector: right side minus left side


def out_size(n: int, k: int, stride: int = 1, pad: int = 0) -> int:
    return (n + 2 * pad - k) // stride + 1


def patches(img: np.ndarray, k: int, stride: int = 1, pad: int = 0) -> np.ndarray:
    """Every k by k window the kernel visits, one flattened window per row, left to right then top to bottom."""
    if k > img.shape[0] + 2 * pad or k > img.shape[1] + 2 * pad:
        raise ValueError("kernel is bigger than the image")
    img = np.pad(img, pad)
    rows, cols = out_size(img.shape[0], k, stride), out_size(img.shape[1], k, stride)
    return np.array([img[i * stride:i * stride + k, j * stride:j * stride + k].ravel() for i in range(rows) for j in range(cols)])


def conv2d(img: np.ndarray, kern: np.ndarray, stride: int = 1, pad: int = 0) -> np.ndarray:
    """Slide the kernel over the image: multiply each window by the kernel and add. Same nine weights everywhere."""
    n = out_size(img.shape[0], kern.shape[0], stride, pad)
    return (patches(img, kern.shape[0], stride, pad) @ kern.ravel()).reshape(n, -1)


def max_pool(x: np.ndarray, size: int = 2) -> np.ndarray:
    h, w = x.shape[0] // size, x.shape[1] // size
    return x[:h * size, :w * size].reshape(h, size, w, size).max(axis=(1, 3))


def fit_kernel(img: np.ndarray, target: np.ndarray, steps: int = 3000, lr: float = 0.05, k: int = 3) -> np.ndarray:
    """Learn a kernel from examples: nudge its nine weights until its output map matches the target map."""
    P, w = patches(img, k), np.zeros(k * k)
    for _ in range(steps):
        w -= lr * P.T @ (P @ w - target.ravel()) / len(P)  # gradient of the mean squared error
    return w.reshape(k, k)


def dense_weights(n: int, k: int) -> int:
    """Weights a fully connected layer would need to map the n by n image to the same size output map."""
    return n * n * out_size(n, k) ** 2


if __name__ == "__main__":
    out = conv2d(IMG, V)
    print("feature map row 3:", out[3], " pooled:\n", max_pool(out))
    print("learned kernel:\n", np.round(fit_kernel(IMG, out), 2))
    print("conv weights", V.size, "vs dense", dense_weights(8, 3))
