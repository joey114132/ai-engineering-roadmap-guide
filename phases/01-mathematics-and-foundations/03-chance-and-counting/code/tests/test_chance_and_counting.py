# 레슨 01/03 테스트: 경우의 수 세기, 주사위 확률, 스팸 필터의 조건부 확률과 시뮬레이션 수렴
import importlib.util
import math
import pathlib

import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_chance", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def test_comb_counts_ways_to_choose_and_matches_the_standard_library():
    assert m.comb(5, 2) == 10 and m.comb(10, 3) == 120 and m.comb(7, 0) == 1 and m.comb(3, 5) == 0
    assert all(m.comb(n, k) == math.comb(n, k) for n in range(12) for k in range(n + 1))
    with pytest.raises(ValueError):
        m.comb(-1, 2)


def test_two_dice_have_thirty_six_outcomes_and_six_of_them_sum_to_seven():
    total, hit = m.count_outcomes(2, lambda roll: sum(roll) == 7)
    assert (total, hit) == (36, 6) and math.isclose(hit / total, 1 / 6)


def test_natural_frequencies_for_ten_thousand_emails():
    c = m.counts(10_000, 0.02, 0.99, 0.05)
    assert c == {"spam_flagged": 198, "spam_missed": 2, "good_flagged": 490, "good_passed": 9310}


def test_bayes_equals_the_ratio_of_counts():
    c = m.counts(10_000, 0.02, 0.99, 0.05)
    by_counts = c["spam_flagged"] / (c["spam_flagged"] + c["good_flagged"])
    assert math.isclose(m.bayes(0.02, 0.99, 0.05), by_counts) and round(by_counts, 4) == 0.2878


def test_a_more_common_spam_or_a_pickier_filter_raises_the_answer():
    assert m.bayes(0.5, 0.99, 0.05) > m.bayes(0.02, 0.99, 0.05)
    assert round(m.bayes(0.02, 0.99, 0.005), 4) == 0.8016


def test_bayes_rejects_numbers_that_are_not_probabilities():
    with pytest.raises(ValueError):
        m.bayes(1.2, 0.9, 0.1)
    with pytest.raises(ValueError):
        m.bayes(0.5, 0.9, -0.1)


def test_simulation_is_repeatable_and_settles_near_the_exact_answer():
    a = m.simulate(100_000, 0.02, 0.99, 0.05, seed=1)
    assert repr(a) == repr(m.simulate(100_000, 0.02, 0.99, 0.05, seed=1))  # nan != nan, so compare text
    assert abs(a[-1] - m.bayes(0.02, 0.99, 0.05)) < 0.03


def test_early_estimates_wander_more_than_late_ones():
    t = m.simulate(20_000, 0.02, 0.99, 0.05, seed=3)
    exact = m.bayes(0.02, 0.99, 0.05)
    assert abs(t[300] - exact) > abs(t[-1] - exact)
