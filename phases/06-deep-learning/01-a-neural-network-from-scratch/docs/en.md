# A Neural Network from Scratch

> Watch a tiny network teach itself a pattern that no single straight line can separate.

**Type:** Build   **Prerequisites:** vectors and matrices, gradients and descent   **Time:** ~15 minutes

![Cover illustration for A Neural Network from Scratch](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A neural network is a stack of small dials that turn an input into a guess. Picture sorting marbles into two jars where the right jar depends on two traits together, so no straight divider works.

A hidden layer first bends the picture until one divider can work. After a wrong guess, backpropagation hands the blame back to every dial, and each dial turns a little to shrink the error.

## Key Terms

- **Hidden layer**: a middle row of units that reshapes the input before the final guess.
- **Activation**: a bend, such as tanh, applied to each unit so stacked layers can learn curves.
- **Loss**: one number for how wrong the guesses are. Training tries to push it down.
- **Backpropagation**: the chain rule run backward, giving every weight its share of the blame.
- **Learning rate**: how far each weight moves along its blame per step.

## The Problem

XOR says yes when exactly one of two inputs is on. Plotted, the two yes points sit on opposite corners, so a single line always misclassifies one corner. How can a model learn it?

## The Concept

Real AI models are this same loop at a huge scale: guess, measure the loss, send blame back, nudge the weights.

[![The decision region bends around four points as the network trains](../assets/clip.gif)](../assets/clip.mp4)

*The red region bends until each corner is on its own side.*

![One training step goes forward, then blame flows back](../assets/diagram-train-step.png)

*The guess goes forward and the blame comes back.*

![A hidden layer lets one line separate XOR](../assets/diagram-why-hidden.png)

*Without a hidden layer one line gets at most 3 of 4 right.*

![Loss against steps for three learning rates](../assets/fig-learning-rate.png)

*Too small is slow, and a huge rate throws the loss up.*

<details><summary>The math (optional)</summary>

With a sigmoid output and cross-entropy loss, the blame at the output is `(out - y) / n`. The hidden blame is that, times the output weights, times the tanh slope `1 - h²`. A test compares every gradient with `(L(w+ε) - L(w-ε)) / 2ε` and they agree to 1e-6.

An untrained network scores near `ln 2 = 0.693`, a coin flip. Here the loss starts at 0.671. With learning rate 0.5 and 3000 steps it falls to 0.0016 with 4 of 4 right. A rate of 60 pushes the loss above its start.

</details>

## Build It

Forward pass, then backward pass with the chain rule, then one downhill step.

```python
def forward(p, X):
    h = np.tanh(X @ p["W1"] + p["b1"])
    return h, sigmoid(h @ p["W2"] + p["b2"])

def grads(p, X, Y):
    h, out = forward(p, X)
    d2 = (out - Y) / len(X)
    d1 = (d2 @ p["W2"].T) * (1 - h ** 2)
    return {"W2": h.T @ d2, "b2": d2.sum(0), "W1": X.T @ d1, "b1": d1.sum(0)}
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/06-deep-learning/01-a-neural-network-from-scratch -q
python3 phases/06-deep-learning/01-a-neural-network-from-scratch/code/main.py
```

## Use It

PyTorch computes `grads` for any network with `loss.backward()`. Compare its gradients with ours on the same weights.

Sources: [PyTorch build the model](https://docs.pytorch.org/tutorials/beginner/basics/buildmodel_tutorial.html),
[Neural Networks and Deep Learning](http://neuralnetworksanddeeplearning.com/).

## Ship It

`outputs/skill-gradient-check.md` checks a hand-written backward pass against finite differences before any training run.

## Exercises

1. Set `hidden=1` and train. Say what happens to the accuracy.
2. Try learning rates 0.01, 0.5 and 5. Which first drops below 0.1?
3. Change `tanh` to `sigmoid` in `forward` and fix `grads` to match.
