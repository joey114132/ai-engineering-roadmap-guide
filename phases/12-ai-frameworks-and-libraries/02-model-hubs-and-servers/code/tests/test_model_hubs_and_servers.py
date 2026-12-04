# 레슨 12/02 테스트: 허브의 브랜치는 움직이고 커밋은 고정되며, 연속 배칭이 정적 배칭보다 빨리 끝난다
import importlib.util
import pathlib
import random

import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_hubs_servers", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

L = [8, 2, 2, 7, 2, 2]  # the lesson's six replies, in tokens
SLOTS = 3


def test_a_branch_moves_but_a_commit_id_stays_put():
    hub = m.Hub()
    old = hub.push("demo/tiny", {"weights": "v1"})
    hub.push("demo/tiny", {"weights": "v2"})
    assert hub.pull("demo/tiny")[1] == {"weights": "v2"}
    assert hub.pull("demo/tiny", old) == (old, {"weights": "v1"})


def test_pulling_an_unknown_ref_fails_loudly():
    with pytest.raises(KeyError):
        m.Hub().pull("demo/none")


def test_static_batching_waits_for_the_longest_reply_of_each_batch():
    s = m.static(L, SLOTS)
    assert m.total(s) == 8 + 7 == 15
    assert s[1][2] == 8  # a 2-token reply still leaves at step 8


def test_continuous_batching_refills_a_slot_the_moment_it_frees():
    c = m.continuous(L, SLOTS)
    assert m.total(c) == 9
    assert c[4] == (2, 2, 4) and c[5] == (2, 4, 6)  # slot 2 serves the 5th reply at 2..4, then the 6th at 4..6


def test_every_reply_runs_for_exactly_its_own_length_when_continuous():
    c = m.continuous(L, SLOTS)
    assert all(c[i][2] - c[i][1] == n for i, n in enumerate(L))


def test_busy_share_is_work_over_slot_steps():
    assert m.busy(L, m.continuous(L, SLOTS), SLOTS) == pytest.approx(23 / 27)
    assert m.busy(L, m.static(L, SLOTS), SLOTS) == pytest.approx(23 / 45)


def test_continuous_is_never_slower_than_static_on_random_workloads():
    rng = random.Random(7)
    for _ in range(50):
        ls = [rng.randint(1, 12) for _ in range(rng.randint(1, 12))]
        k = rng.randint(1, 4)
        assert m.total(m.continuous(ls, k)) <= m.total(m.static(ls, k))


def test_paged_blocks_waste_under_one_block_per_reply():
    assert m.kv_slots(L, block=2) == 24
    assert m.kv_slots(L, block=2, reserve=8) == 48
    assert m.kv_slots(L, block=2) - sum(L) < len(L) * 2
