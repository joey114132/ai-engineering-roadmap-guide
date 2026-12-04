# 레슨 05/03 테스트: 훈련 오차의 단조 감소, 교차 검증의 겹 분할, 차수 선택, 봉인한 시험 점수, 엿보기 편향
import importlib.util
import pathlib

import numpy as np

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_honest", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

X, Y = m.make_data()
(XD, YD), (XT, YT) = m.split(X, Y)
TRAIN, CV = m.sweep(XD, YD)


def test_the_training_error_never_rises_as_the_model_gets_more_flexible():
    assert all(b <= a + 1e-9 for a, b in zip(TRAIN, TRAIN[1:]))


def test_the_validation_error_turns_upward_while_the_training_error_stays_low():
    best = int(np.argmin(CV))
    assert 0 < best < len(CV) - 1 and CV[-1] > 10 * CV[best] and TRAIN[-1] <= TRAIN[best]


def test_every_row_is_held_out_exactly_once_in_cross_validation():
    parts = m.folds(30, 5)
    assert sorted(np.concatenate(parts)) == list(range(30)) and {len(p) for p in parts} == {6}


def test_the_chosen_degree_is_a_middle_one_not_the_flattest_or_the_stiffest():
    assert 3 <= m.pick(XD, YD) <= 5


def test_the_sealed_test_rows_share_nothing_with_the_development_rows():
    assert len(XD) == len(XT) == 30 and not set(XD) & set(XT)


def test_the_chosen_model_beats_a_stiff_line_and_the_mean_on_the_test_rows():
    d = m.pick(XD, YD)
    err = lambda deg: m.mse(m.fit(XD, YD, deg), XT, YT)
    assert err(d) < err(1) and err(d) < float(np.var(YT))


def test_the_best_of_many_guessers_looks_good_only_on_the_rows_used_to_pick_it():
    chosen, fresh = m.peeking_gap()
    assert chosen >= 0.7 and abs(fresh - 0.5) < 0.05
