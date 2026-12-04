# Stage 06: Deep learning

This stage moves from hand-designed features and classic models to neural networks that learn their own features from raw data. You will build the main architectures (feed-forward networks, CNNs, recurrent networks, Transformers), then learn the two big frameworks and how to use a GPU. It rests on the gradients of stage 01 and the training-and-evaluation habits of stage 05. It leads straight into stage 07, where Transformers are applied to language.

**Before you start:** stages 01, 03 and 05. You should be comfortable with matrix shapes and with how gradient descent works.
**Rough effort:** about 5 to 8 weeks part-time (rough). A GPU speeds up the last topic but is not needed for the others.

## Neural networks

**What it is.** A neural network is a stack of layers, each a matrix multiply followed by a simple nonlinear function such as tanh or ReLU. Training adjusts the weights by gradient descent, with gradients computed by backpropagation, which is the chain rule applied layer by layer from the loss backwards.
**Why it matters.** Every deep architecture, including large language models, is this idea at scale. If you can write the forward and backward pass by hand once, framework behaviour stops being magic.
**Do this.** Train a two-layer network on XOR in NumPy with hand-written gradients. A linear model cannot solve XOR, so success proves the hidden layer matters.

```python
import numpy as np
rng = np.random.default_rng(0)
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
y = np.array([[0], [1], [1], [0]], dtype=float)
W1, b1 = rng.normal(size=(2, 8)), np.zeros(8)
W2, b2 = rng.normal(size=(8, 1)), np.zeros(1)
sigmoid = lambda z: 1 / (1 + np.exp(-z))
for step in range(5000):
    h = np.tanh(X @ W1 + b1)
    p = sigmoid(h @ W2 + b2)
    dz2 = (p - y) / len(X)               # gradient of mean cross-entropy w.r.t. logits
    dW2, db2 = h.T @ dz2, dz2.sum(axis=0)
    dh = (dz2 @ W2.T) * (1 - h ** 2)
    dW1, db1 = X.T @ dh, dh.sum(axis=0)
    for P, G in ((W1, dW1), (b1, db1), (W2, dW2), (b2, db2)):
        P -= 0.5 * G
print(p.round(2).ravel())
```

**Tick it when** the printed predictions are close to `[0, 1, 1, 0]` and you can derive the `dz2` line on paper.
**Read:** [Neural Networks and Deep Learning (Nielsen)](http://neuralnetworksanddeeplearning.com/) and [Dive into Deep Learning, multilayer perceptrons](https://d2l.ai/chapter_multilayer-perceptrons/index.html).

## CNNs

**What it is.** A convolutional neural network (CNN) slides small learned filters across an image, so the same pattern detector works at every position. Pooling shrinks the image between layers. Early layers find edges, later layers find shapes and objects. Residual connections let very deep CNNs train.
**Why it matters.** CNNs made modern computer vision work, and their ideas of weight sharing and local structure appear in audio, video and robotics perception.
**Do this.** Define a small CNN for 28 by 28 grey images in PyTorch. Check the output shape and account for every parameter by hand.

```python
import torch
from torch import nn
model = nn.Sequential(
    nn.Conv2d(1, 8, kernel_size=3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
    nn.Conv2d(8, 16, kernel_size=3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
    nn.Flatten(), nn.Linear(16 * 7 * 7, 10),
)
print(model(torch.randn(4, 1, 28, 28)).shape)
print(sum(p.numel() for p in model.parameters()))
```

**Tick it when** the shape is `[4, 10]`, the parameter count is 9098, and you can write the three terms that add up to it (80, 1168 and 7850).
**Read:** [Dive into Deep Learning, convolutional neural networks](https://d2l.ai/chapter_convolutional-neural-networks/index.html) and [Deep Residual Learning for Image Recognition](https://arxiv.org/abs/1512.03385).

## RNNs & LSTMs

**What it is.** A recurrent neural network (RNN) reads a sequence one step at a time and carries a hidden state forward as memory. Plain RNNs struggle to remember far back because gradients shrink over many steps. The LSTM adds gates that decide what to keep, write and forget, which makes long memories easier to train.
**Why it matters.** Recurrent models handled text, speech and time series before Transformers, and they remain useful for streaming signals and small devices. They also teach why long-range dependence is hard.
**Do this.** Train an LSTM to output the first bit of a random bit sequence after reading the whole thing. Try sequence lengths 5 and 50 and compare how fast the loss falls.

```python
import torch
from torch import nn

class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.rnn = nn.LSTM(input_size=1, hidden_size=16, batch_first=True)
        self.head = nn.Linear(16, 1)
    def forward(self, x):                      # x: (batch, time, 1)
        out, _ = self.rnn(x)
        return self.head(out[:, -1])           # read the last time step

torch.manual_seed(0)
T = 20
net = Net()
opt = torch.optim.Adam(net.parameters(), lr=1e-2)
for step in range(300):
    x = torch.randint(0, 2, (64, T, 1)).float()
    y = x[:, 0]                                # remember the first bit
    loss = nn.functional.binary_cross_entropy_with_logits(net(x), y)
    opt.zero_grad(); loss.backward(); opt.step()
print(loss.item())
```

**Tick it when** you have final losses for `T = 5` and `T = 50` side by side, and can explain what you saw in terms of gradients through time.
**Read:** [Dive into Deep Learning, long short-term memory](https://d2l.ai/chapter_recurrent-modern/lstm.html) and [the torch.nn.LSTM reference](https://docs.pytorch.org/docs/stable/generated/torch.nn.LSTM.html).

## Transformers

**What it is.** A Transformer replaces recurrence with attention. Each position forms a query, compares it with every position's key, turns the scores into weights with a softmax and takes a weighted sum of the values. Many such attention heads, plus feed-forward layers and residual connections, are stacked into a model that processes all positions in parallel.
**Why it matters.** Transformers power language models, many vision models and speech systems. Stages 07 and 08 are built on them, so attention must feel ordinary before you get there.
**Do this.** Implement scaled dot-product attention with a causal mask in NumPy and print the weights of the second token.

```python
import numpy as np

def attention(Q, K, V, causal=False):
    scores = Q @ K.T / np.sqrt(Q.shape[-1])
    if causal:
        scores = np.where(np.tril(np.ones_like(scores)) == 1, scores, -1e9)
    w = np.exp(scores - scores.max(axis=-1, keepdims=True))
    w /= w.sum(axis=-1, keepdims=True)
    return w @ V, w

x = np.random.default_rng(0).normal(size=(5, 16))
out, w = attention(x, x, x, causal=True)
print(out.shape, w.round(2)[1], w.sum(axis=-1))
```

**Tick it when** the second token's weights are zero beyond position 1, every row sums to 1, and (if PyTorch is installed) your output matches `torch.nn.functional.scaled_dot_product_attention(q, k, v, is_causal=True)` within rounding.
**Read:** [Attention Is All You Need](https://arxiv.org/abs/1706.03762) and [Dive into Deep Learning, attention and Transformers](https://d2l.ai/chapter_attention-mechanisms-and-transformers/index.html).

## PyTorch

**What it is.** PyTorch is a tensor library with automatic differentiation. You define a model as an `nn.Module`, wrap data in a `Dataset` and `DataLoader`, and write the training loop yourself: forward pass, loss, `backward()`, optimiser step. The explicit loop is the main reason researchers like it.
**Why it matters.** Most research code and open-source models are in PyTorch, so reading and modifying it is a core job skill.
**Do this.** Train a small network on a problem a straight line cannot solve (the sign of a product), then measure accuracy with gradients turned off.

```python
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset

torch.manual_seed(0)
X = torch.randn(1000, 2)
y = (X[:, 0] * X[:, 1] > 0).float().unsqueeze(1)
loader = DataLoader(TensorDataset(X, y), batch_size=64, shuffle=True)
model = nn.Sequential(nn.Linear(2, 16), nn.ReLU(), nn.Linear(16, 1))
opt = torch.optim.Adam(model.parameters(), lr=1e-2)
loss_fn = nn.BCEWithLogitsLoss()
for epoch in range(20):
    for xb, yb in loader:
        opt.zero_grad()
        loss = loss_fn(model(xb), yb)
        loss.backward()
        opt.step()
with torch.no_grad():
    print(((model(X) > 0).float() == y).float().mean().item())
```

**Tick it when** accuracy is well above 0.5, and you can say what happens if you delete `opt.zero_grad()`.
**Read:** [PyTorch Learn the Basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html) and [Build the neural network](https://docs.pytorch.org/tutorials/beginner/basics/buildmodel_tutorial.html).

## TensorFlow

**What it is.** TensorFlow is Google's machine-learning framework, and Keras is its high-level interface for defining, compiling and fitting models. You describe layers, choose a loss and an optimiser, and `fit` runs the loop for you.
**Why it matters.** Many production systems, mobile deployments and older codebases use TensorFlow or Keras. Knowing both frameworks makes you useful on any team and keeps you from confusing one framework's quirks with deep learning itself.
**Do this.** Rebuild the sign-of-a-product model from the previous topic in Keras and compare the code length and the final accuracy.

```python
import numpy as np
import tensorflow as tf

rng = np.random.default_rng(0)
X = rng.normal(size=(1000, 2)).astype("float32")
y = (X[:, 0] * X[:, 1] > 0).astype("float32")
model = tf.keras.Sequential([
    tf.keras.Input(shape=(2,)),
    tf.keras.layers.Dense(16, activation="relu"),
    tf.keras.layers.Dense(1, activation="sigmoid"),
])
model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
model.fit(X, y, epochs=20, batch_size=64, verbose=0)
print(model.evaluate(X, y, verbose=0))
```

**Tick it when** `evaluate` prints a loss and an accuracy well above 0.5, and you can map each Keras line to the PyTorch loop you wrote earlier.
**Read:** [TensorFlow beginner quickstart](https://www.tensorflow.org/tutorials/quickstart/beginner) and [the Keras Sequential model guide](https://www.tensorflow.org/guide/keras/sequential_model).

## GPU computing

**What it is.** A GPU runs thousands of simple operations in parallel, which suits matrix multiplication. Tensors must be moved to the GPU's memory before use, and GPU calls run asynchronously, so timing needs a synchronise step. Lower precision such as fp16 or bf16 uses less memory and is faster on suitable hardware.
**Why it matters.** Training and serving costs are mostly GPU time and GPU memory. Knowing why a run is out of memory or slow is a core skill for AI engineers.
**Do this.** Time a large matrix multiply on your device, then in half precision if you have a GPU. Run `nvidia-smi` in another terminal while it works.

```python
import time
import torch

device = "cuda" if torch.cuda.is_available() else "cpu"
a = torch.randn(2048, 2048, device=device)

def bench(fn, n=10):
    fn()                                   # warm-up
    if device == "cuda":
        torch.cuda.synchronize()
    t = time.perf_counter()
    for _ in range(n):
        fn()
    if device == "cuda":
        torch.cuda.synchronize()
    return (time.perf_counter() - t) / n

print(device, "fp32 seconds per matmul:", bench(lambda: a @ a))
if device == "cuda":
    ah = a.half()
    print("fp16:", bench(lambda: ah @ ah))
    print(torch.cuda.max_memory_allocated() / 1e9, "GB peak")
```

**Tick it when** you can explain why removing `synchronize` would give a misleadingly small time, and (with a GPU) fp16 is faster than fp32. With no GPU, you have read the CUDA notes and can say what the missing half of the script would measure.
**Read:** [PyTorch CUDA semantics](https://docs.pytorch.org/docs/stable/notes/cuda.html) and [Automatic mixed precision](https://docs.pytorch.org/docs/stable/amp.html).

## Stage project

Train the same image classifier in both frameworks and measure what changes.

1. In PyTorch, load FashionMNIST with `torchvision.datasets.FashionMNIST(..., download=True, transform=ToTensor())`. Make train and test `DataLoader`s and hold out 10,000 training images for validation.
2. Train a two-layer MLP baseline and a small CNN, logging train loss and validation accuracy per epoch. Save the curves as a PNG.
3. Move training to the GPU if you have one, add `torch.autocast`, and record seconds per epoch for each setup. Without a GPU, report CPU timing only.
4. Rebuild the CNN in Keras, load the same data with `tf.keras.datasets.fashion_mnist.load_data()`, and compare its test accuracy and the line count of the two training scripts.
5. Write a short table with model, parameters, test accuracy and time per epoch, and list three mistakes the learning curves help you spot.

Done when the CNN beats the MLP on the test set, both curves are saved, the table is filled in, and you can explain any gap between the two frameworks' accuracies.
