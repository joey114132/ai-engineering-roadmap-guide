# 레슨 15/03 테스트: 골든 세트 정확도, 전체와 구간별 문턱, 평균이 올라도 막히는 후보, 뒤집힌 예시, CI 종료 코드
import importlib.util
import pathlib

import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_gate_release", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

ROWS = m.make_rows()


def test_the_golden_set_has_the_two_slices_in_the_planned_sizes():
    assert len(ROWS) == 400
    assert sum(r[1] == "rare" for r in ROWS) == 80


def test_accuracy_of_a_model_that_is_always_right_is_one():
    oracle = lambda x, s: 1  # noqa: E731
    ones = [r for r in ROWS if r[2] == 1]
    assert m.accuracy(oracle, ones) == 1.0
    assert 0.4 < m.accuracy(oracle, ROWS) < 0.6


def test_accuracy_refuses_an_empty_set():
    with pytest.raises(ValueError):
        m.accuracy(m.BASELINE, [])


def test_a_model_is_always_allowed_to_replace_itself():
    assert m.gate(m.BASELINE, m.BASELINE, ROWS) == []


def test_the_better_candidate_passes():
    assert m.gate(m.BASELINE, m.CANDIDATES["better on both"], ROWS) == []


def test_a_higher_average_is_still_blocked_when_one_slice_collapses():
    cand = m.CANDIDATES["tuned for the majority"]
    b, c = m.scores(m.BASELINE, ROWS), m.scores(cand, ROWS)
    assert c["overall"] > b["overall"]  # the average went up
    fails = m.gate(m.BASELINE, cand, ROWS)
    assert len(fails) == 1 and "rare" in fails[0]


def test_a_candidate_that_lowers_the_overall_score_is_blocked():
    fails = m.gate(m.BASELINE, m.CANDIDATES["over-tuned"], ROWS)
    assert any(f.startswith("overall") for f in fails)


def test_flips_count_examples_the_candidate_fixed_and_broke():
    fixed, broken = m.flips(m.BASELINE, m.CANDIDATES["tuned for the majority"], ROWS)
    b, c = m.scores(m.BASELINE, ROWS), m.scores(m.CANDIDATES["tuned for the majority"], ROWS)
    assert fixed - broken == round((c["overall"] - b["overall"]) * len(ROWS))


def test_ci_exit_code_is_zero_for_a_pass_and_one_for_a_block(capsys):
    assert m.run_ci(m.BASELINE, m.CANDIDATES["better on both"], ROWS) == 0
    assert m.run_ci(m.BASELINE, m.CANDIDATES["over-tuned"], ROWS) == 1
    assert "BLOCKED" in capsys.readouterr().out


def test_one_broken_example_is_noise_and_does_not_block():
    x0, s0, _ = ROWS[0]
    one_off = lambda x, s: 1 - m.BASELINE(x, s) if x == x0 else m.BASELINE(x, s)  # noqa: E731
    assert m.flips(m.BASELINE, one_off, ROWS) in ((1, 0), (0, 1))
    assert m.gate(m.BASELINE, one_off, ROWS) == []


def test_the_numbers_quoted_in_the_lesson():
    shown = lambda c: [f"{v:.3f}" for v in m.scores(c, ROWS).values()]  # noqa: E731
    assert shown(m.BASELINE) == ["0.787", "0.800", "0.738"]
    assert shown(m.CANDIDATES["better on both"]) == ["0.840", "0.838", "0.850"]
    assert shown(m.CANDIDATES["tuned for the majority"]) == ["0.795", "0.838", "0.625"]
    assert m.flips(m.BASELINE, m.CANDIDATES["tuned for the majority"], ROWS) == (40, 37)
