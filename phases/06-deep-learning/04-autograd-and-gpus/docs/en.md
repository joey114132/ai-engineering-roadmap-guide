# Autograd and GPUs

> Build the machine that finds every gradient for you, and see why GPUs fit its math.

**Type:** Build   **Prerequisites:** a neural network from scratch   **Time:** ~15 minutes

![Cover illustration for Autograd and GPUs](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

Training needs the slope of the loss for every weight. Imagine writing down each step as you cook a dish, so you can read the list backward and see which ingredient changed the taste. That written list is what autograd keeps.

A GPU then runs the many independent multiplications on that list at once, like a kitchen with thousands of cooks.

## Key Terms

- **Gradient**: how much the output changes when one input is nudged a little.
- **Autograd**: code that records each operation, then walks the record backward to get every gradient.
- **Computation graph**: the recorded steps, with a node for each number and arrows from inputs to results.
- **Tensor**: an n-dimensional array of numbers that frameworks move between devices.
- **GPU**: a chip with thousands of small lanes, built to do many simple operations together.

## The Problem

Writing a backward pass by hand for every new model is slow and easy to get wrong. A model also runs vast numbers of multiplications. How can a framework get every gradient and still run fast?

## The Concept

PyTorch and TensorFlow record the graph, walk it backward, and hand the independent multiplies to a GPU.

[![Values flow forward through a graph, then gradients flow back](../assets/clip.gif)](../assets/clip.mp4)

*Blue values go forward, then orange gradients come back.*

![Autograd computes forward and then walks back](../assets/diagram-autograd.png)

*The framework writes the backward pass for you.*

![A matmul splits into independent dot products](../assets/diagram-gpu-parallel.png)

*Each dot product can run on its own lane.*

![Loop and vectorised matmul time against size](../assets/fig-loop-vs-vector.png)

*One vectorised call beats a Python loop at every size.*

<details><summary>The math (optional)</summary>

The neuron is `out = tanh(w·x + b)` with w = 0.8, x = 2, b = -1, so `out = 0.537`. The tanh slope is `1 - out²`, or 0.712. Then `dw = 0.712 × x = 1.42`, `dx = 0.712 × w = 0.57` and `db = 0.71`. A value used twice adds both paths: `x·x` at x = 3 gives 6.

A 64 by 64 matmul is 4096 independent dot products and `2 × 64³ = 524288` operations. A test checks each gradient against a finite difference.

</details>

## Build It

Each operation stores a small function that sends its gradient back to its inputs.

```python
def __mul__(self, o):
    o = o if isinstance(o, Value) else Value(o)
    out = Value(self.data * o.data, (self, o))
    def back():  # d(ab)/da = b and d(ab)/db = a
        self.grad += o.data * out.grad
        o.grad += self.data * out.grad
    out._back = back
    return out
```

`backward()` walks `graph(out)` in reverse and calls each `_back`.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/06-deep-learning/04-autograd-and-gpus -q
python3 phases/06-deep-learning/04-autograd-and-gpus/code/main.py
```

## Use It

PyTorch does this with `loss.backward()`, and TensorFlow with `tf.GradientTape`. Both run on a GPU when one is present. Compare `neuron` with the same numbers in PyTorch.

Sources: [PyTorch CUDA notes](https://docs.pytorch.org/docs/stable/notes/cuda.html),
[TensorFlow quickstart](https://www.tensorflow.org/tutorials/quickstart/beginner).

## Ship It

`outputs/skill-autograd-debug.md` checks a framework gradient against a finite difference and finds a broken graph.

## Exercises

1. Add a `__pow__` method and check its gradient with a finite difference.
2. Call `backward()` twice without zeroing and say why the gradients grow.
3. Time `matmul_loop` for n = 128 and predict the ratio to `A @ B`.
