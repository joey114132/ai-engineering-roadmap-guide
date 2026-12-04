# 레슨 06/01 테스트: 역전파 기울기가 수치 미분과 맞고, 은닉층이 있는 작은 신경망만 XOR 을 배우는 것
import importlib.util
import pathlib

import numpy as np

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_nn", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def test_backprop_gradient_matches_finite_differences():
    p = m.init()
    g = m.grads(p, m.X, m.Y)
    for k in p:
        flat = p[k].reshape(-1)  # a view: nudging it changes p[k]
        for i in range(flat.size):
            old = flat[i]
            flat[i] = old + 1e-6
            hi = m.loss(p, m.X, m.Y)
            flat[i] = old - 1e-6
            lo = m.loss(p, m.X, m.Y)
            flat[i] = old
            assert abs((hi - lo) / 2e-6 - g[k].reshape(-1)[i]) < 1e-6


def test_one_small_step_downhill_lowers_the_loss():
    p = m.init()
    assert m.loss(m.step(p, m.X, m.Y, 0.1), m.X, m.Y) < m.loss(p, m.X, m.Y)


def test_untrained_network_scores_near_a_coin_flip():
    assert abs(m.loss(m.init(), m.X, m.Y) - np.log(2)) < 0.3


def test_trained_network_gets_all_four_xor_cases_right():
    p, history = m.train(m.init(), m.X, m.Y, lr=0.5, steps=3000)
    assert m.accuracy(p, m.X, m.Y) == 4
    assert history[-1] < 0.05 < history[0]


def test_loss_never_rises_with_a_small_learning_rate():
    _, history = m.train(m.init(), m.X, m.Y, lr=0.1, steps=300)
    assert all(b <= a + 1e-12 for a, b in zip(history, history[1:]))


def test_a_straight_line_can_never_get_xor_fully_right():
    w, b = np.zeros(2), 0.0  # logistic regression: one weight per input and no hidden layer
    for _ in range(5000):
        out = 1 / (1 + np.exp(-(m.X @ w + b)))
        w -= 0.5 * m.X.T @ (out - m.Y[:, 0]) / 4
        b -= 0.5 * float(np.mean(out - m.Y[:, 0]))
    pred = (m.X @ w + b > 0).astype(float)
    assert (pred == m.Y[:, 0]).sum() <= 3


def test_too_large_a_learning_rate_makes_the_loss_jump_up():
    _, history = m.train(m.init(), m.X, m.Y, lr=60.0, steps=50)
    assert max(history) > history[0] + 0.1


def test_forward_shapes_follow_the_layer_sizes():
    h, out = m.forward(m.init(hidden=7), m.X)
    assert h.shape == (4, 7) and out.shape == (4, 1)
    assert ((out > 0) & (out < 1)).all()
