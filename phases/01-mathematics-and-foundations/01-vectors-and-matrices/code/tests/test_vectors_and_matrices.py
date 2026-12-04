# 레슨 01/01 테스트: 벡터와 행렬 곱, 합성 순서, 2x2 고유벡터가 직선 위에 머무는 것
import importlib.util
import math
import pathlib

import numpy as np
import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_vectors_matrices", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

A = [[1.5, 0.5], [0.5, 1.5]]  # the lesson's matrix: pulls the sheet along one diagonal


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def test_dot_matches_hand_calculation_and_rejects_different_lengths():
    assert m.dot([1, 2, 3], [4, 5, 6]) == 32
    with pytest.raises(ValueError, match="length"):
        m.dot([1, 2], [1, 2, 3])


def test_three_by_two_matrix_times_length_two_vector_gives_length_three():
    W = [[1, 0], [0, 1], [2, 3]]
    out = m.matvec(W, [4, 5])
    assert out == [4, 5, 23]
    assert np.allclose(out, np.array(W) @ np.array([4, 5]))
    with pytest.raises(ValueError, match="shape"):
        m.matvec(W, [1, 2, 3])


def test_one_matrix_for_two_steps_is_the_product_in_that_order():
    B = [[0.0, -1.0], [1.0, 0.0]]
    x = [2.0, 1.0]
    both = m.matvec(m.matmul(A, B), x)  # B acts first, then A
    assert np.allclose(both, m.matvec(A, m.matvec(B, x)))
    assert not np.allclose(m.matmul(A, B), m.matmul(B, A))


def test_eigenvalues_of_the_lesson_matrix_are_two_and_one():
    lams = [lam for lam, _ in m.eig2(A)]
    assert np.allclose(lams, [2.0, 1.0])


def test_eigenvector_stays_on_its_line_and_is_scaled_by_its_eigenvalue():
    for lam, v in m.eig2(A):
        Av = m.matvec(A, v)
        assert math.isclose(cross(v, Av), 0.0, abs_tol=1e-12)
        assert np.allclose(Av, [lam * c for c in v])


def test_any_other_arrow_is_turned_off_its_line():
    out = m.matvec(A, [1.0, 0.0])
    assert out == [1.5, 0.5]
    assert abs(cross([1.0, 0.0], out)) > 0.1
    assert math.isclose(math.degrees(math.atan2(out[1], out[0])), 18.43, abs_tol=0.01)


def test_determinant_is_the_area_the_unit_square_grows_to():
    sq = [m.matvec(A, p) for p in ([0, 0], [1, 0], [1, 1], [0, 1])]
    shoelace = 0.5 * abs(sum(cross(sq[i], sq[(i + 1) % 4]) for i in range(4)))
    lams = [lam for lam, _ in m.eig2(A)]
    assert math.isclose(shoelace, m.det2(A)) and math.isclose(m.det2(A), lams[0] * lams[1])


def test_eig2_agrees_with_numpy_up_to_order_and_sign():
    lams, vecs = np.linalg.eig(np.array(A))
    for lam, v in m.eig2(A):
        k = int(np.argmin(abs(lams - lam)))
        assert math.isclose(lams[k], lam) and math.isclose(abs(np.dot(vecs[:, k], v)), 1.0)


def test_a_pure_rotation_has_no_arrow_that_keeps_its_line():
    with pytest.raises(ValueError, match="no real eigenvector"):
        m.eig2([[0.0, -1.0], [1.0, 0.0]])


def test_repeating_the_matrix_pulls_every_arrow_toward_the_top_eigenvector():
    x = [1.0, -0.2]
    for _ in range(20):
        x = m.matvec(A, x)
    top = m.eig2(A)[0][1]
    assert abs(cross(m.unit(x), top)) < 1e-5


def test_blend_goes_from_identity_to_the_matrix_without_moving_the_eigenvector_line():
    assert m.blend(A, 0.0) == [[1.0, 0.0], [0.0, 1.0]] and m.blend(A, 1.0) == A
    v = m.eig2(A)[0][1]
    for t in (0.25, 0.5, 0.75):
        assert math.isclose(cross(v, m.matvec(m.blend(A, t), v)), 0.0, abs_tol=1e-12)
