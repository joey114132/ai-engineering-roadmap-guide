# 레슨 16/02 테스트: 데이터 병렬의 shard 분할, 가중 평균 기울기가 전체 기울기와 같은 것, 워커 수와 무관한 학습, 속도 향상의 한계
import importlib.util
import pathlib

import numpy as np
import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_gpus_machines", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

ROWS = m.make_data()


def test_shards_cover_every_row_exactly_once():
    parts = m.shard(ROWS, 3)
    assert sorted(sum(parts, [])) == sorted(ROWS) and [len(p) for p in parts] == [86, 85, 85]


def test_weighted_average_of_shard_gradients_is_the_full_batch_gradient():
    full = m.grad(0.3, -0.2, ROWS)
    parts = m.shard(ROWS, 3)
    merged = m.allreduce([m.grad(0.3, -0.2, p) for p in parts], [len(p) for p in parts])
    assert merged == pytest.approx(full, abs=1e-12)


def test_a_plain_mean_is_wrong_when_shards_are_uneven():
    parts = [ROWS[:16], ROWS[16:]]
    grads = [m.grad(0.3, -0.2, p) for p in parts]
    plain = [sum(g[i] for g in grads) / 2 for i in range(2)]
    assert max(abs(a - b) for a, b in zip(plain, m.grad(0.3, -0.2, ROWS))) > 0.05


def test_one_worker_and_four_workers_learn_the_same_line():
    one, four = m.train(1), m.train(4)
    assert np.allclose(one["loss"], four["loss"], atol=1e-9) and one["w"] == pytest.approx(four["w"], abs=1e-9)


def test_training_finds_the_line_behind_the_data():
    out = m.train(4, steps=200)
    assert abs(out["w"] - 2) < 0.1 and abs(out["b"] - 1) < 0.1 and out["loss"][-1] < out["loss"][0] / 50


def test_one_worker_pays_no_communication():
    assert m.step_time(1) == m.BATCH * m.T_EX


def test_more_workers_are_faster_but_each_worker_is_used_less_well():
    ks = [1, 2, 4, 8, 16]
    speed = [m.speedup(k) for k in ks]
    eff = [s / k for s, k in zip(speed, ks)]
    assert speed == sorted(speed) and all(a > b for a, b in zip(eff, eff[1:]))


def test_the_speedup_numbers_quoted_in_the_lesson():
    assert [round(m.speedup(k), 2) for k in (2, 4, 8, 16)] == [1.52, 2.06, 2.51, 2.81]
    assert m.speedup(16) < 3.0


def test_communication_grows_toward_a_ceiling_as_workers_are_added():
    comm = [m.step_time(k) - m.BATCH * m.T_EX / k for k in (2, 4, 8, 64)]
    assert comm == sorted(comm) and comm[-1] < 2 * m.RING_MS
