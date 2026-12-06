# Convolutions

> See one small stencil slide over a picture and find the edges in it.

**Type:** Build   **Prerequisites:** vectors and matrices, a neural network from scratch   **Time:** ~15 minutes

![Cover illustration for Convolutions](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A convolution slides a small window over a picture and scores every spot. Imagine pressing a stencil onto a photo at each place and asking how well the picture matches it.

The same stencil is used everywhere, so a pattern is found wherever it sits. A learned stencil first finds edges, and later layers combine edges into shapes.

## Key Terms

- **Kernel**: the small grid of weights that slides over the image. Its numbers are what the model learns.
- **Feature map**: the grid of scores the kernel makes, one per window position.
- **Stride**: how many pixels the window moves between scores.
- **Padding**: extra border pixels added so the window can also centre on the edge.
- **Pooling**: shrinking a map by keeping only the strongest score in each small block.

## The Problem

An 8 by 8 image run through a plain layer to a same-sized map needs 2304 weights. An object moved one pixel looks like new input. How can a model learn an edge once and find it anywhere?

## The Concept

Image models reuse one small kernel everywhere, so they need far fewer weights and spot a pattern wherever it appears.

[![A kernel slides over an image and fills a feature map](../assets/clip.gif)](../assets/clip.mp4)

*The blue window slides and each score fills one cell.*

![One window times the kernel gives one number](../assets/diagram-slide.gif)

*Multiply the window by the kernel and add.*

![A small CNN stacks convolution, pooling and a classifier](../assets/diagram-cnn-stack.gif)

*Nine shared weights replace thousands.*

![Image, edge map and pooled map side by side](../assets/fig-feature-maps.gif)

*Left edges score positive and right edges negative.*

<details><summary>The math (optional)</summary>

The output size is `(n + 2p - k) / s + 1` for image size `n`, kernel size `k`, padding `p` and stride `s`. For `n = 8` and `k = 3` that is 6, or 8 with padding 1, or 3 with stride 2.

The kernel is `[-1, 0, 1]` in every row: right pixels minus left pixels. On the bright square it scores 3 on the left edge, 0 inside, and -3 on the right edge. A dense layer to the same 6 by 6 map needs 64 times 36, which is 2304 weights. A test learns the kernel back from examples by gradient descent.

</details>

## Build It

Collect every window, then one matrix product scores them all.

```python
def patches(img, k, stride=1, pad=0):
    img = np.pad(img, pad)
    rows, cols = out_size(img.shape[0], k, stride), out_size(img.shape[1], k, stride)
    return np.array([img[i*stride:i*stride+k, j*stride:j*stride+k].ravel()
                     for i in range(rows) for j in range(cols)])

def conv2d(img, kern, stride=1, pad=0):
    n = out_size(img.shape[0], kern.shape[0], stride, pad)
    return (patches(img, kern.shape[0], stride, pad) @ kern.ravel()).reshape(n, -1)
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/06-deep-learning/02-convolutions -q
python3 phases/06-deep-learning/02-convolutions/code/main.py
```

## Use It

PyTorch has `torch.nn.Conv2d` with the same kernel, stride and padding. Feed it the same kernel and compare its output with `conv2d`.

Sources: [d2l convolutional networks](https://d2l.ai/chapter_convolutional-neural-networks/index.html),
[PyTorch tutorials](https://docs.pytorch.org/tutorials/beginner/basics/intro.html).

## Ship It

`outputs/skill-conv-shape-check.md` computes the output size of a conv layer and the weights it saves.

## Exercises

1. Use `V.T` as the kernel and say which edges light up.
2. Try `stride=2` and `pad=1` and predict the output shape first.
3. Shift `IMG` by two columns and compare the two edge maps.
