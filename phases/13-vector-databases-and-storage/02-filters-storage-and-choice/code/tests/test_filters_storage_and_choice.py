# 레슨 13/02 테스트: 사후 필터는 결과가 k개보다 줄고 사전 필터는 k개를 지키며, int8 저장은 메모리를 4분의 1로 줄이되 재현율이 조금 떨어진다
import importlib.util
import pathlib

import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_filters_storage", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

P, T, QS = m.make_world()


def test_post_filter_keeps_only_passing_points_out_of_the_k_nearest():
    q = QS[0]
    got = m.post_filter(P, T, q, 5, 0.25)
    assert set(got) <= set(m.nearest(P, q, 5)) and all(T[i] < 0.25 for i in got) and len(got) <= 5


def test_pre_filter_returns_the_nearest_passing_points():
    q = QS[0]
    got = m.pre_filter(P, T, q, 5, 0.25)
    ok = [i for i in range(len(P)) if T[i] < 0.25]
    assert got == m.nearest(P, q, 5, ok) and len(got) == 5


def test_pre_filter_never_returns_fewer_than_post_filter():
    for q in QS:
        for s in (0.5, 0.1, 0.02):
            assert len(m.pre_filter(P, T, q, 5, s)) >= len(m.post_filter(P, T, q, 5, s))


def test_lesson_numbers_mean_results_per_query():
    for s, post in ((1.0, 5.0), (0.5, 2.65), (0.25, 1.32), (0.1, 0.53), (0.02, 0.02)):
        assert m.mean_results(m.post_filter, P, T, QS, 5, s) == pytest.approx(post, abs=0.01)
        assert m.mean_results(m.pre_filter, P, T, QS, 5, s) == 5.0


def test_a_million_vectors_of_768_numbers_take_a_quarter_of_the_memory_as_int8():
    assert m.vector_bytes(1_000_000, 768, 4) == 3_072_000_000
    assert m.vector_bytes(1_000_000, 768, 1) == 768_000_000


def test_int8_codes_stay_in_range_and_rebuild_within_half_a_step():
    V, _ = m.make_vectors()
    codes, scale = m.to_int8(V)
    assert all(-127 <= c <= 127 for v in codes for c in v)
    assert max(abs(c * scale - x) for cv, v in zip(codes, V) for c, x in zip(cv, v)) <= scale / 2 + 1e-12


def test_int8_search_keeps_most_of_the_true_neighbours():
    V, qs = m.make_vectors()
    assert m.int8_recall(V, qs, 5) == pytest.approx(0.975, abs=0.001)
