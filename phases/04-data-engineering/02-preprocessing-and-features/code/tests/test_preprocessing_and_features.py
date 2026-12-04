# 레슨 04/02 테스트: 학습 구간 통계만 쓰는 전처리, 원-핫, 파생 특성, 누수 비교
import importlib.util
import math
import pathlib

import numpy as np

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_preproc", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def test_split_has_no_overlap_and_is_repeatable():
    tr, te = m.split(12, 0.25, seed=0)
    assert len(tr) == 9 and len(te) == 3 and not set(tr) & set(te)
    tr2, te2 = m.split(12, 0.25, seed=0)
    assert list(te) == list(te2)


def test_numeric_stats_by_hand_fill_the_gap_with_the_median():
    p = m.fit_numeric(np.array([1.0, 3.0, np.nan, 5.0]))
    assert p["median"] == 3.0 and p["mean"] == 3.0 and math.isclose(p["std"], math.sqrt(2))


def test_train_rows_come_out_with_mean_zero_and_spread_one():
    tr, _ = m.split(len(m.AGE))
    p = m.fit_numeric(m.AGE[tr])
    z = m.apply_numeric(p, m.AGE[tr])
    assert math.isclose(z.mean(), 0.0, abs_tol=1e-9) and math.isclose(z.std(), 1.0)


def test_test_rows_are_scaled_with_train_numbers_so_their_mean_is_not_zero():
    tr, te = m.split(len(m.AGE))
    p = m.fit_numeric(m.AGE[tr])
    assert abs(m.apply_numeric(p, m.AGE[te]).mean()) > 0.05


def test_fitting_on_all_rows_leaks_the_test_set_into_the_statistics():
    tr, te = m.split(len(m.AGE))
    honest, leaky = m.leak_gap(m.AGE, tr, te)
    assert honest != leaky
    p_all = m.fit_numeric(m.AGE)
    assert not math.isclose(p_all["mean"], m.fit_numeric(m.AGE[tr])["mean"])


def test_one_hot_columns_come_from_train_and_unknown_city_is_all_zeros():
    p = m.fit_preprocessor(np.array([30.0, 40.0, 50.0]), ["Seoul", "Busan", "Seoul"])
    assert p["cats"] == ["Busan", "Seoul"]
    row = m.transform(p, np.array([35.0]), ["Jeju"])
    assert row.shape == (1, 4) and row[0, 1:3].sum() == 0


def test_missing_city_takes_the_most_common_train_city():
    p = m.fit_preprocessor(np.array([30.0, 40.0, 50.0]), ["Seoul", "Busan", "Seoul"])
    row = m.transform(p, np.array([35.0]), [None])
    assert list(row[0, 1:3]) == [0.0, 1.0]


def test_train_and_test_matrices_have_the_same_columns():
    tr, te = m.split(len(m.AGE))
    city = np.array(m.CITY, dtype=object)
    p = m.fit_preprocessor(m.AGE[tr], city[tr])
    assert m.transform(p, m.AGE[tr], city[tr]).shape[1] == m.transform(p, m.AGE[te], city[te]).shape[1]


def test_the_age_flag_is_a_new_column_built_from_the_old_one():
    p = m.fit_preprocessor(np.array([30.0, 40.0, 50.0]), ["Seoul", "Seoul", "Seoul"])
    row = m.transform(p, np.array([45.0, 44.0]), ["Seoul", "Seoul"])
    assert list(row[:, -1]) == [1.0, 0.0]
