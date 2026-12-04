# 레슨 01/02: 기울기를 구해 골짜기를 한 걸음씩 내려가고 학습률 한계를 확인하는 경사 하강법
CURVE = [2.0, 8.0]  # how sharply the loss bends along x and along y


def f(p: list[float]) -> float:
    """The loss: a bowl whose floor is at (1, -0.5), steeper along y than along x."""
    return (p[0] - 1) ** 2 + 4 * (p[1] + 0.5) ** 2


def grad(p: list[float]) -> list[float]:
    """The slope of the loss along each axis, worked out by hand."""
    return [2 * (p[0] - 1), 8 * (p[1] + 0.5)]


def num_grad(fn, p: list[float], h: float = 1e-5) -> list[float]:
    """The same slope found by nudging each number a tiny bit up and down. Works for any loss."""
    out = []
    for i in range(len(p)):
        up, down = list(p), list(p)
        up[i] += h
        down[i] -= h
        out.append((fn(up) - fn(down)) / (2 * h))
    return out


def step(p: list[float], g: list[float], lr: float) -> list[float]:
    """Move against the slope, by lr times as much as the slope says."""
    return [c - lr * gc for c, gc in zip(p, g)]


def descend(p0: list[float], lr: float, steps: int) -> list[list[float]]:
    """Every position on the way down, the start included."""
    path = [list(p0)]
    for _ in range(steps):
        path.append(step(path[-1], grad(path[-1]), lr))
    return path


def lr_limit() -> float:
    """Each step multiplies the distance by 1 - lr * curvature, so |1 - lr * c| < 1 needs lr < 2 / c."""
    return 2 / max(CURVE)


def steps_to(lr: float, tol: float = 1e-3, limit: int = 2000, p0=(-2.0, 1.5)) -> int | None:
    """How many steps until the loss drops below tol, or None if it never does."""
    p = list(p0)
    for n in range(limit):
        if f(p) < tol:
            return n
        p = step(p, grad(p), lr)
        if f(p) > 1e12:
            return None
    return None


if __name__ == "__main__":
    print("rate limit", lr_limit())
    for lr in (0.01, 0.1, 0.24, 0.3):
        print(f"lr={lr}: steps to loss<0.001 = {steps_to(lr)}, loss after 30 steps = {f(descend([-2.0, 1.5], lr, 30)[-1]):.3g}")
