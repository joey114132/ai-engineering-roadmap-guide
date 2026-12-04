---
name: conv-shape-check
description: Use when you stack convolution or pooling layers and need the output size, when a shape error appears between conv layers, or when you want to know how many weights a conv layer saves over a dense one.
---

# Conv shape check

1. Write each layer as image size n, kernel k, padding p, stride s. The output size is `(n + 2p - k) / s + 1`, rounded down.
2. Chain the layers: each output size is the next layer's n. A pooling layer of size 2 halves n, rounded down.
3. Count weights: a conv layer has `k * k` per input channel per filter. A dense layer to the same map has `n * n * out * out`.
4. If the size reaches zero or the kernel is bigger than the padded image, say which layer breaks.

Return the size after every layer and the weight counts. Never change the kernel size to make the shapes fit without saying so.
