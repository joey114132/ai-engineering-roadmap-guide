# Fine-Tune and Shrink

> Teach a big model something new by training a sliver, then shrink it by rounding.

**Type:** Build   **Prerequisites:** matrices, gradient descent   **Time:** ~15 minutes

![Cover illustration for Fine-Tune and Shrink](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A frozen model is a printed poster. LoRA leaves the poster alone and trains a thin overlay on top, made of two small sheets multiplied together. The overlay carries the whole change.

Quantization then rounds every weight onto a coarse grid so the model fits in less memory. The grid step is set by the largest weight, so one huge outlier makes every small weight round more coarsely.

## Key Terms

- **Open weights**: a model whose trained numbers you can download and run yourself. Its license says how you may use it.
- **Fine-tuning**: continuing to train a pretrained model on your own examples so it learns a style or task.
- **LoRA**: fine-tuning that freezes the model and trains two small matrices whose product is added to a big one.
- **Quantization**: storing each weight with fewer bits. It saves memory but adds rounding error.

## The Problem

A model with billions of numbers will not fit in your laptop's memory, and changing all of them to teach it your format costs too much. How can you train only a sliver, and store the result in less memory without wrecking it?

## The Concept

Both tricks lean on structure: a useful change is small in rank, and most weights are small.

[![Weights rounded to fewer and fewer bits as a staircase](../assets/clip.gif)](../assets/clip.mp4)

*The same weights are rounded to 8, 6, 5, 4, 3 and 2 bits. The staircase gets coarser and the error grows.*

![LoRA adds a small trained path next to a frozen layer](../assets/diagram-lora.gif)

*The frozen layer and the small path both see the input, and their results are added.*

![One outlier sets a coarse step for the whole tensor](../assets/diagram-outlier.gif)

*One step for everything costs far more error than a step per block.*

![LoRA loss by rank and rounding error by bits](../assets/fig-rank-and-outlier.gif)

*Rank 2 matches a rank 2 change, and blocks repair the outlier's damage.*

<details><summary>The math (optional)</summary>

LoRA replaces `W` by `W + B A`, where `A` is r by d and `B` is d by r. It trains `2dr` numbers instead of `d²`. For d = 4096 and r = 8 that is 65,536 against 16,777,216, which is 0.39%. `B` starts at zero, so training starts from the frozen model.

At `b` bits the grid has `2^(b-1) - 1` steps on each side of zero. The step is the largest weight divided by that count. One outlier of 30 gives a step of 0.236 at 8 bits, so the mean error is 0.061 against 0.0085 with blocks of 64. A model of 7 billion weights takes 14 GB at 16 bits, 7 GB at 8 and 3.5 GB at 4.

</details>

## Build It

`lora_fit` trains only `A` and `B`, and `quantize` rounds each block to its own grid.

```python
A, B = rng.normal(0, 0.1, (r, d)), np.zeros((d, r))
for _ in range(steps):
    E = (W0 + B @ A) @ X - W1 @ X
    G = 2 * E @ X.T / E.size
    A, B = A - lr * B.T @ G, B - lr * G @ A.T

step = np.abs(chunk).max() / levels
out[i:i + size] = np.round(chunk / step) * step
```

Rank 1 cannot match a rank 2 change, and its loss stalls.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/08-large-language-models/03-fine-tune-and-shrink -q
python3 phases/08-large-language-models/03-fine-tune-and-shrink/code/main.py
```

## Use It

PEFT trains LoRA on a real model, and Transformers loads quantized weights. Before running any open model, read its model card for the license and size.

Sources: [LoRA paper](https://arxiv.org/abs/2106.09685), [PEFT docs](https://huggingface.co/docs/peft/index),
[Transformers quantization](https://huggingface.co/docs/transformers/main/en/quantization/overview),
[LLM.int8()](https://arxiv.org/abs/2208.07339).

## Ship It

`outputs/skill-lora-and-quantization-check.md` plans a LoRA run and checks a quantization for outliers.

## Exercises

1. Raise the true change to rank 3 and find the smallest working LoRA rank.
2. Move the outlier to 3.0 and see how much the per-tensor error improves.
3. Compute the memory of a 13 billion weight model at 4 bits.
