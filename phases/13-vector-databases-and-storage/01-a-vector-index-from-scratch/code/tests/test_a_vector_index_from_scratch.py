# 레슨 13/01 테스트: 전수 검색이 정답이고, 군집 색인(IVF)은 probe 수가 늘수록 재현율이 오르며 훨씬 적은 점만 본다
import importlib.util
import pathlib

import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_vector_index", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

P = m.make_data(m.N)
IDX = m.build(P, m.LISTS)
QS = m.make_queries()


def test_brute_force_returns_the_k_closest_points_in_order():
    q = QS[0]
    ids = m.brute(P, q, 5)
    assert len(ids) == 5
    assert [m.d2(P[i], q) for i in ids] == sorted(m.d2(p, q) for p in P)[:5]


def test_every_point_sits_in_exactly_one_list_of_its_nearest_centre():
    centres, lists = IDX
    assert sorted(i for l in lists for i in l) == list(range(len(P)))
    for j, l in enumerate(lists):
        for i in l:
            assert min(range(len(centres)), key=lambda c: m.d2(P[i], centres[c])) == j


def test_probing_every_list_finds_exactly_what_brute_force_finds():
    for q in QS[:10]:
        ids, ops, _ = m.search(IDX, P, q, 5, nprobe=m.LISTS)
        assert ids == m.brute(P, q, 5) and ops == m.LISTS + len(P)


def test_probing_one_list_scans_a_small_part_of_the_data():
    ids, ops, probed = m.search(IDX, P, QS[0], 5, nprobe=1)
    assert len(probed) == 1 and ops < len(P) / 4


def test_recall_counts_how_many_true_neighbours_were_found():
    assert m.recall([1, 2, 3, 4, 5], [1, 2, 3, 9, 8]) == 0.6


def test_lesson_numbers_recall_rises_with_probes_while_work_stays_far_below_brute_force():
    got = {n: m.evaluate(IDX, P, QS, 5, n) for n in (1, 2, 3)}
    assert got[1][0] == pytest.approx(0.877, abs=0.001) and got[1][1] == pytest.approx(56, abs=1)
    assert got[2][0] == pytest.approx(0.987, abs=0.001) and got[2][1] == pytest.approx(107, abs=1)
    assert got[3][0] == 1.0 and got[3][1] == pytest.approx(160, abs=1)
    assert got[3][1] < len(P) / 3


def test_recall_never_drops_when_more_lists_are_probed():
    r = [m.evaluate(IDX, P, QS, 5, n)[0] for n in range(1, m.LISTS + 1)]
    assert r == sorted(r)
