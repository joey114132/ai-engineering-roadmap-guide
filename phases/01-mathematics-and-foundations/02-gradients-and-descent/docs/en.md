# Gradients and Descent

> Learn how a model finds its best settings by feeling the slope and stepping downhill.

**Type:** Build   **Prerequisites:** high-school algebra, Vectors and Matrices   **Time:** ~15 minutes

![Cover illustration for Gradients and Descent](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

Gradient descent finds a loss's lowest point by stepping downhill again and again. On a foggy hillside you feel only which way the ground tilts, and you stride farther where it is steeper.

A stride that is too long jumps over the valley floor and lands higher on the far slope. That slope is steeper, so the next jump is longer and lands higher still.

## Key Terms

- **Loss**: one number that says how wrong a model is. Training tries to make it small.
- **Gradient**: the slope of the loss along each setting. It points uphill, so we step the other way.
- **Learning rate**: how far to step per unit of slope. Often written lr.
- **Gradient descent**: repeat "measure the slope, step against it" until the loss stops falling.
- **Curvature**: how sharply the loss bends. The steepest bend caps the safe learning rate.

## The Problem

A model has thousands of settings, and nobody can see the loss surface. You can only compute the loss and its slope at the spot you stand on. How do you reach the bottom with that alone?

## The Concept

Training is descent on a loss, so the learning rate decides whether a model learns, crawls or blows up.

[![Three paths down one valley at three step sizes](../assets/clip.gif)](../assets/clip.mp4)

*Grey crawls, green arrives, orange jumps farther off with every step.*

![The loop of measuring the slope and stepping](../assets/diagram-descent-loop.png)

*The loop needs only the slope at the current spot.*

![Three step sizes on one valley](../assets/diagram-step-sizes.png)

*Too small takes 226 steps, 0.1 takes 21, and 0.3 never arrives.*

![Loss against step for four learning rates](../assets/fig-loss-by-rate.png)

*The loss falls below 0.25 and blows up above it.*

<details><summary>The math (optional)</summary>

The loss is `f(x, y) = (x - 1)² + 4(y + 0.5)²`, with its floor at (1, -0.5) and a start loss of 25 at (-2, 1.5). The slope is `(2(x - 1), 8(y + 0.5))`, and a step is `p - lr * slope`.

Each step multiplies the distance from the floor by `1 - lr * c`, where c is the curvature: 2 along x and 8 along y. This shrinks only if `|1 - lr * c| < 1`, so `lr < 2 / 8 = 0.25`. At lr 0.1 the factors are 0.8 and 0.2. At lr 0.3 the y factor is -1.4, so each jump overshoots and grows.

</details>

## Build It

The slope can be found by hand, or by nudging each number a tiny bit up and down, which works for any loss.

```python
def num_grad(fn, p, h=1e-5):
    out = []
    for i in range(len(p)):
        up, down = list(p), list(p)
        up[i] += h
        down[i] -= h
        out.append((fn(up) - fn(down)) / (2 * h))
    return out
```

`step(p, g, lr)` moves each number against its slope, and `descend` repeats it. `lr_limit()` returns 0.25.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/01-mathematics-and-foundations/02-gradients-and-descent -q
python3 phases/01-mathematics-and-foundations/02-gradients-and-descent/code/main.py
```

## Use It

Deep learning frameworks compute the slope for you with automatic differentiation, and optimizers such as SGD and Adam apply the step. Compare `num_grad` with that exact slope.

Sources: [Dive into Deep Learning, calculus](https://d2l.ai/chapter_preliminaries/calculus.html),
[Adam: A Method for Stochastic Optimization](https://arxiv.org/abs/1412.6980).

## Ship It

`outputs/skill-learning-rate-check.md` checks a training run for a learning rate that is too small or too big.

## Exercises

1. Change `CURVE` to `[2.0, 20.0]` and predict the new `lr_limit()`.
2. Run `descend` from `[3.0, 3.0]` at lr 0.1 and find the step where the loss first drops below 0.001.
3. Use `num_grad` on `lambda p: abs(p[0])` at 0 and explain why the slope is not defined there.
