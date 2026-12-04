# 레슨 05/01 테스트: 직선 회귀(경사 하강 대 정확한 해), 로지스틱 분류 경계, 기준선과의 비교
import importlib.util
import math
import pathlib

import numpy as np

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_fit_line", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

X1, Y1 = m.make_line_data()
XB, YB = m.make_blobs()


def test_gradient_descent_lands_on_the_exact_least_squares_line():
    hist = m.fit_line_gd(X1, Y1)
    w, b, _ = hist[-1]
    ew, eb = m.fit_line_exact(X1, Y1)
    assert math.isclose(w, ew, abs_tol=0.02) and math.isclose(b, eb, abs_tol=0.02)


def test_the_error_never_goes_up_while_the_line_is_fitted():
    losses = [h[2] for h in m.fit_line_gd(X1, Y1)]
    assert all(b <= a + 1e-12 for a, b in zip(losses, losses[1:]))


def test_the_fitted_line_beats_always_predicting_the_mean():
    w, b, loss = m.fit_line_gd(X1, Y1)[-1]
    assert m.baseline_mse(Y1) == float(np.var(Y1))
    assert loss < 0.25 * m.baseline_mse(Y1)


def test_the_exact_line_has_no_better_neighbour():
    ew, eb = m.fit_line_exact(X1, Y1)
    best = m.mse(ew, eb, X1, Y1)
    assert all(m.mse(ew + dw, eb + db, X1, Y1) >= best for dw in (-0.1, 0.1) for db in (-0.1, 0.1))


def test_sigmoid_turns_any_score_into_a_probability_between_zero_and_one():
    s = m.sigmoid(np.array([-50.0, -1.0, 0.0, 1.0, 50.0]))
    assert s[2] == 0.5 and np.all((s >= 0) & (s <= 1)) and math.isclose(s[1] + s[3], 1.0)


def test_the_boundary_classifier_beats_the_majority_baseline():
    w, b, _, acc = m.fit_logistic_gd(XB, YB)[-1]
    assert m.baseline_acc(YB) == 0.5
    assert acc >= 0.85 and m.accuracy(YB, m.predict_class(w, b, XB)) == acc


def test_a_point_on_the_boundary_gets_probability_one_half():
    w, b, _, _ = m.fit_logistic_gd(XB, YB)[-1]
    p = np.array([[1.0, -(w[0] + b) / w[1]]])  # solve w.x + b = 0 for the second coordinate
    assert math.isclose(float(m.sigmoid(p @ w + b)[0]), 0.5)


def test_lowering_the_threshold_never_lowers_recall():
    w, b, _, _ = m.fit_logistic_gd(XB, YB)[-1]
    rec = [m.recall(YB, m.predict_class(w, b, XB, t)) for t in (0.7, 0.5, 0.3)]
    assert rec[0] <= rec[1] <= rec[2]
