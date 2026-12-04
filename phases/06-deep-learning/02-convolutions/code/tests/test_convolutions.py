# 레슨 06/02 테스트: 합성곱의 크기 공식, 손계산 값, 이동해도 같은 응답, 풀링, 학습된 커널, 가중치 개수
import importlib.util
import pathlib

import numpy as np
import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_conv", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def test_output_size_follows_the_formula():
    assert m.out_size(8, 3) == 6
    assert m.out_size(8, 3, stride=2) == 3
    assert m.out_size(8, 3, pad=1) == 8
    assert m.conv2d(m.IMG, m.V).shape == (6, 6)
    assert m.conv2d(m.IMG, m.V, pad=1).shape == (8, 8)


def test_one_window_matches_hand_arithmetic():
    img = np.arange(9.0).reshape(3, 3)
    assert m.conv2d(img, m.V)[0, 0] == (2 + 5 + 8) - (0 + 3 + 6)  # right column minus left column


def test_flat_image_gives_zero_edge_response():
    assert np.allclose(m.conv2d(np.ones((8, 8)), m.V), 0)


def test_edge_kernel_fires_only_on_the_vertical_edges_of_the_square():
    out = m.conv2d(m.IMG, m.V)
    assert out[3].tolist() == [3, 3, 0, 0, -3, -3]  # positive on the left edge, zero inside, negative on the right edge


def test_shifting_the_image_shifts_the_response_the_same_amount():
    shifted = np.roll(m.IMG, 1, axis=1)
    a, b = m.conv2d(m.IMG, m.V), m.conv2d(shifted, m.V)
    assert np.allclose(a[:, :-1], b[:, 1:])


def test_max_pool_keeps_the_strongest_in_each_block():
    x = np.array([[1, 2, 0, 0], [3, 4, 0, 5], [0, 0, 1, 0], [0, 9, 0, 0]], float)
    assert np.array_equal(m.max_pool(x), [[4, 5], [9, 1]])


def test_learned_kernel_finds_the_edge_detector_from_examples():
    k = m.fit_kernel(m.IMG, m.conv2d(m.IMG, m.V), steps=3000, lr=0.05)
    assert np.allclose(k, m.V, atol=0.05)


def test_a_conv_layer_shares_nine_weights_where_a_dense_layer_needs_thousands():
    assert m.V.size == 9
    assert m.dense_weights(8, 3) == 64 * 36 == 2304


def test_kernel_bigger_than_image_is_rejected():
    with pytest.raises(ValueError, match="kernel"):
        m.conv2d(np.ones((2, 2)), m.V)
