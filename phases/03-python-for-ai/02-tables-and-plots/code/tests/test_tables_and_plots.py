# 레슨 03/02 테스트: CSV 를 열 배열로 읽기, 빈 칸 처리, 평균이 같은 두 모델의 분포 차이, 가장 큰 빈틈, 히스토그램 개수
import importlib.util
import pathlib

import numpy as np
import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_tables", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

T = m.read_table(m.CSV)


def test_read_table_makes_one_array_per_column_with_numbers_as_floats():
    assert set(T) == {"run", "model", "acc"} and T["acc"].dtype == float and len(T["run"]) == 17
    assert T["run"][0] == 1 and T["model"][0] == "A"


def test_an_empty_cell_becomes_nan_and_is_dropped_by_group():
    assert int(np.isnan(T["acc"]).sum()) == 1
    g = m.group(T, "model", "acc")
    assert len(g["A"]) == 8 and len(g["B"]) == 8 and not np.isnan(g["B"]).any()


def test_where_keeps_only_the_rows_the_mask_selects_in_every_column():
    sub = m.where(T, T["model"] == "B")
    assert set(map(str, sub["model"])) == {"B"} and len(sub["run"]) == 9 and len(sub["acc"]) == 9


def test_both_models_have_the_same_mean_of_eighty_percent():
    g = m.group(T, "model", "acc")
    assert m.summary(g["A"])[0] == pytest.approx(0.80) and m.summary(g["B"])[0] == pytest.approx(0.80)


def test_the_spread_tells_the_models_apart_where_the_mean_cannot():
    g = m.group(T, "model", "acc")
    assert m.summary(g["A"])[1] < 0.02 < 0.15 < m.summary(g["B"])[1]


def test_the_largest_gap_between_sorted_values_exposes_two_clusters():
    g = m.group(T, "model", "acc")
    assert m.biggest_gap(g["A"]) == pytest.approx(0.02) and m.biggest_gap(g["B"]) == pytest.approx(0.34)


def test_histogram_counts_add_up_and_put_b_at_both_ends():
    g = m.group(T, "model", "acc")
    ca, cb = m.counts(g["A"]), m.counts(g["B"])
    assert ca.sum() == cb.sum() == 8
    assert cb[0] > 0 and cb[-1] > 0 and cb[len(cb) // 2] == 0 and ca[len(ca) // 2] > 0


def test_summary_of_one_value_has_zero_spread_and_empty_input_is_an_error():
    assert m.summary(np.array([0.5])) == (0.5, 0.0, 0.5, 0.5)
    with pytest.raises(ValueError):
        m.summary(np.array([]))


def test_turning_the_empty_score_into_zero_would_pull_the_mean_of_b_down_to_0_71():
    b = m.group(T, "model", "acc")["B"]
    assert np.append(b, 0.0).mean() == pytest.approx(6.40 / 9) and round(float(np.append(b, 0.0).mean()), 2) == 0.71
