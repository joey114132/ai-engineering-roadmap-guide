# 레슨 06/04: 스칼라 autograd(계산 그래프 기록 후 거꾸로 기울기 전파)와 GPU 가 병렬로 처리하는 독립 작업 세기
import math

import numpy as np


class Value:  # a number that remembers how it was made, so gradients can flow back through it
    def __init__(self, data, parents=()):
        self.data, self.grad, self._parents, self._back = float(data), 0.0, parents, lambda: None

    def __add__(self, o):
        o = o if isinstance(o, Value) else Value(o)
        out = Value(self.data + o.data, (self, o))
        def back():  # d(a+b)/da = d(a+b)/db = 1
            self.grad += out.grad
            o.grad += out.grad
        out._back = back
        return out

    def __mul__(self, o):
        o = o if isinstance(o, Value) else Value(o)
        out = Value(self.data * o.data, (self, o))
        def back():  # d(ab)/da = b and d(ab)/db = a
            self.grad += o.data * out.grad
            o.grad += self.data * out.grad
        out._back = back
        return out

    def tanh(self):
        t = math.tanh(self.data)
        out = Value(t, (self,))
        def back():  # slope of tanh is 1 - tanh^2
            self.grad += (1 - t * t) * out.grad
        out._back = back
        return out

    def backward(self):
        for v in reversed(graph(self)):  # the output first, each input after everything that uses it
            if v is self:
                v.grad = 1.0
            v._back()


def graph(out: Value) -> list[Value]:
    """Nodes in an order where every input comes before the node that uses it."""
    order, seen = [], set()

    def visit(v):
        if id(v) not in seen:
            seen.add(id(v))
            for p in v._parents:
                visit(p)
            order.append(v)
    visit(out)
    return order


def neuron(w: Value, x: Value, b: Value) -> Value:
    return (w * x + b).tanh()


def matmul_loop(A, B):
    """Every output cell is its own dot product, so none of them waits for another."""
    return np.array([[sum(A[i, k] * B[k, j] for k in range(A.shape[1])) for j in range(B.shape[1])] for i in range(A.shape[0])])


def independent_dots(n: int, m: int) -> int:
    return n * m


def flops(n: int) -> int:
    return 2 * n ** 3  # n*n outputs, each n multiplies and n adds


if __name__ == "__main__":
    w, x, b = Value(0.8), Value(2.0), Value(-1.0)
    out = neuron(w, x, b)
    out.backward()
    print(f"out {out.data:.3f}  dw {w.grad:.3f}  dx {x.grad:.3f}  db {b.grad:.3f}")
    print("64 by 64 matmul:", independent_dots(64, 64), "independent dot products,", flops(64), "operations")
