# 레슨 06/04 테스트: 작은 autograd 의 기울기가 해석 미분 및 수치 미분과 맞고, 행렬 곱의 독립 작업 수와 벡터화 결과를 확인한다
import importlib.util
import math
import pathlib

import numpy as np

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_autograd", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def test_product_and_sum_rules_come_out_of_backward():
    x, y = m.Value(3.0), m.Value(4.0)
    z = x * y + x
    z.backward()
    assert (z.data, x.grad, y.grad) == (15.0, 5.0, 3.0)  # dz/dx = y + 1, dz/dy = x


def test_a_value_used_twice_collects_both_paths():
    x = m.Value(3.0)
    (x * x).backward()
    assert x.grad == 6.0


def test_tanh_gradient_is_one_minus_the_square():
    x = m.Value(0.5)
    y = x.tanh()
    y.backward()
    assert math.isclose(x.grad, 1 - math.tanh(0.5) ** 2)


def test_neuron_gradients_match_finite_differences():
    def f(w, x, b):
        return m.neuron(m.Value(w), m.Value(x), m.Value(b)).data
    w, x, b = m.Value(0.8), m.Value(2.0), m.Value(-1.0)
    out = m.neuron(w, x, b)
    out.backward()
    for i, v in enumerate((w, x, b)):
        args = [0.8, 2.0, -1.0]
        args[i] += 1e-6
        hi = f(*args)
        args[i] -= 2e-6
        assert abs((hi - f(*args)) / 2e-6 - v.grad) < 1e-6


def test_graph_lists_every_input_before_the_node_that_uses_it():
    out = m.neuron(m.Value(0.8), m.Value(2.0), m.Value(-1.0))
    order = m.graph(out)
    assert order[-1] is out and len(order) == 6  # w, x, b, w*x, w*x+b, tanh
    seen = set()
    for v in order:
        assert all(id(p) in seen for p in v._parents)
        seen.add(id(v))


def test_backward_twice_does_not_double_the_gradient_after_zeroing():
    x = m.Value(2.0)
    y = x * x
    y.backward()
    first = x.grad
    x.grad = 0.0
    y.grad = 0.0
    y.backward()
    assert x.grad == first == 4.0


def test_loop_and_vectorised_matmul_agree():
    rng = np.random.default_rng(0)
    A, B = rng.normal(size=(5, 4)), rng.normal(size=(4, 3))
    assert np.allclose(m.matmul_loop(A, B), A @ B)


def test_a_matmul_is_many_independent_dot_products():
    assert m.independent_dots(64, 64) == 4096
    assert m.flops(64) == 2 * 64 ** 3
