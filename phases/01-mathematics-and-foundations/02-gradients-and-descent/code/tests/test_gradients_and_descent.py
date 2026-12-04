# 레슨 01/02 테스트: 기울기 계산, 한 걸음의 방향, 학습률 한계 0.25 에서 수렴과 발산이 갈리는 것
import importlib.util
import math
import pathlib

import numpy as np
import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_gradients", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

START = [-2.0, 1.5]


def test_the_valley_floor_is_at_one_minus_half_and_the_slope_is_zero_there():
    assert m.f([1.0, -0.5]) == 0.0
    assert m.grad([1.0, -0.5]) == [0.0, 0.0]
    assert m.f(START) == 25.0


def test_slope_by_tiny_nudges_matches_the_formula():
    for p in ([0.3, 0.7], [-2.0, 1.5], [1.0, -0.5]):
        assert np.allclose(m.num_grad(m.f, p), m.grad(p), atol=1e-6)


def test_num_grad_works_on_any_function_not_just_the_lesson_bowl():
    g = m.num_grad(lambda p: p[0] ** 3 + math.sin(p[1]), [2.0, 0.0])
    assert np.allclose(g, [12.0, 1.0], atol=1e-5)


def test_a_small_step_against_the_slope_lowers_the_loss():
    assert m.f(m.step(START, m.grad(START), 0.05)) < m.f(START)


def test_a_good_rate_reaches_the_floor():
    end = m.descend(START, 0.1, 60)[-1]
    assert np.allclose(end, [1.0, -0.5], atol=1e-3) and m.f(end) < 1e-5


def test_each_step_scales_the_distance_from_the_floor_by_one_minus_lr_times_curvature():
    path = m.descend(START, 0.1, 3)
    for a, b in zip(path, path[1:]):
        assert math.isclose((b[1] + 0.5) / (a[1] + 0.5), 1 - 0.1 * 8)
        assert math.isclose((b[0] - 1) / (a[0] - 1), 1 - 0.1 * 2)


def test_the_rate_limit_is_two_over_the_steepest_curvature():
    assert m.lr_limit() == 0.25
    assert m.f(m.descend(START, 0.24, 300)[-1]) < 1e-6
    assert m.f(m.descend(START, 0.26, 300)[-1]) > m.f(START)


def test_a_smaller_rate_needs_more_steps_and_an_oversized_one_never_arrives():
    assert m.steps_to(0.01) > m.steps_to(0.1) > 0
    assert m.steps_to(0.3) is None
