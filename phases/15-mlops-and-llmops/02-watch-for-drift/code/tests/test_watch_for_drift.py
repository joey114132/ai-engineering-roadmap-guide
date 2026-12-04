# 레슨 15/02 테스트: PSI 가 분포 변화에 반응하는 것, 정상 창은 조용한 것, 경보 시점, 범위 밖 값, span 기록
import importlib.util
import math
import pathlib
import random

import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_watch_drift", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def sample(mean=0.0, sd=1.0, n=500, seed=1):
    rng = random.Random(seed)
    return [rng.gauss(mean, sd) for _ in range(n)]


def test_psi_of_a_sample_against_itself_is_zero():
    ref = sample()
    assert m.psi(ref, ref) == pytest.approx(0.0, abs=1e-9)


def test_psi_grows_as_the_live_mean_moves_away():
    ref = sample(n=2000, seed=0)
    scores = [m.psi(ref, sample(mean=s, seed=2)) for s in (0.0, 0.3, 0.6, 1.0)]
    assert scores == sorted(scores) and scores[-1] > 5 * scores[0]


def test_psi_is_never_negative():
    ref = sample(n=2000, seed=0)
    assert all(m.psi(ref, sample(mean=s, seed=3)) >= 0 for s in (-1.0, 0.0, 0.5))


def test_a_wider_spread_with_the_same_mean_is_also_drift():
    ref = sample(n=2000, seed=0)
    assert m.psi(ref, sample(sd=2.0, seed=4)) > m.THRESHOLD


def test_values_beyond_the_reference_range_are_counted_not_dropped():
    ref = sample(n=1000, seed=0)
    far = m.psi(ref, [50.0] * 300)
    assert math.isfinite(far) and far > 5 * m.THRESHOLD


def test_clean_windows_stay_under_the_threshold():
    ref, windows = m.make_stream()
    rows = m.watch(ref, windows)
    assert not any(r["alert"] for r in rows[: m.SHIFT_AT])


def test_the_first_alert_comes_within_two_windows_of_the_shift():
    ref, windows = m.make_stream()
    first = next(r["window"] for r in m.watch(ref, windows) if r["alert"])
    assert m.SHIFT_AT <= first <= m.SHIFT_AT + 2


def test_once_the_shift_is_large_every_later_window_alerts():
    ref, windows = m.make_stream()
    rows = m.watch(ref, windows)
    first = next(r["window"] for r in rows if r["alert"])
    assert all(r["alert"] for r in rows[first:])


def test_span_logs_name_and_time_even_when_the_step_fails():
    log = []
    with m.span(log, "predict"):
        pass
    with pytest.raises(RuntimeError):
        with m.span(log, "bad"):
            raise RuntimeError("boom")
    assert [r["span"] for r in log] == ["predict", "bad"] and all(r["ms"] >= 0 for r in log)


def test_the_numbers_quoted_in_the_lesson():
    ref, windows = m.make_stream()
    psis = [r["psi"] for r in m.watch(ref, windows)]
    assert max(psis[: m.SHIFT_AT]) < 0.04
    assert [round(psis[i], 2) for i in (5, 6, 11)] == [0.12, 0.47, 3.88]
