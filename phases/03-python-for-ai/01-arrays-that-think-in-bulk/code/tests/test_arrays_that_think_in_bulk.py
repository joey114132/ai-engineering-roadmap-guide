# 레슨 03/01 테스트: 브로드캐스팅 모양 규칙, 열 표준화, 반복문 버전과의 일치, 가장 가까운 이웃이 바뀌는 것
import importlib.util
import pathlib

import numpy as np
import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_arrays", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

X = m.X


def test_broadcast_shape_follows_the_right_to_left_rule_and_matches_numpy():
    for a, b in (((6, 2), (2,)), ((3, 1), (1, 4)), ((5, 1, 3), (4, 1)), ((2, 3), (2, 3))):
        assert m.broadcast_shape(a, b) == np.broadcast_shapes(a, b)
    assert m.broadcast_shape((6, 2), (2,)) == (6, 2) and m.broadcast_shape((3, 1), (1, 4)) == (3, 4)


def test_broadcast_shape_rejects_sizes_that_neither_match_nor_are_one():
    with pytest.raises(ValueError, match="cannot broadcast"):
        m.broadcast_shape((3,), (4,))
    with pytest.raises(ValueError):
        np.ones(3) + np.ones(4)


def test_standardize_gives_every_column_mean_zero_and_spread_one():
    Z = m.standardize(X)
    assert Z.shape == X.shape and np.allclose(Z.mean(axis=0), 0) and np.allclose(Z.std(axis=0), 1)


def test_the_loop_version_gives_the_same_numbers_as_the_bulk_version():
    assert np.allclose(m.standardize_loop(X.tolist()), m.standardize(X))


def test_the_mean_row_is_stretched_not_copied():
    stretched = np.broadcast_to(X.mean(axis=0), X.shape)
    assert stretched.strides[0] == 0 and stretched.shape == X.shape


def test_subtracting_a_row_mean_by_mistake_is_a_shape_error_until_keepdims():
    with pytest.raises(ValueError):
        X - X.mean(axis=1)
    assert (X - X.mean(axis=1, keepdims=True)).shape == X.shape


def test_pairwise_distances_are_symmetric_with_a_zero_diagonal_and_match_a_loop():
    D = m.pairwise(X)
    assert D.shape == (6, 6) and np.allclose(D, D.T) and np.allclose(np.diag(D), 0)
    assert np.isclose(D[0, 3], np.linalg.norm(X[0] - X[3]))


def test_standardizing_changes_who_is_nearest_to_email_zero():
    assert m.nearest(X, 0) == 1 and m.nearest(m.standardize(X), 0) == 2


def test_the_loop_version_visits_every_number_three_times_for_mean_spread_and_apply():
    assert m.loop_steps(X) == X.size * 3 == 36
