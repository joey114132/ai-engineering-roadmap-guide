# 레슨 15/01 테스트: 실행 기록 한 줄, 최고 실행 찾기, 같은 설정의 재현, 내용 해시로 버전 매기기
import importlib.util
import json
import pathlib

import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_track_version", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def test_log_run_appends_one_json_line_per_run(tmp_path):
    f = tmp_path / "runs.jsonl"
    m.log_run(f, {"lr": 0.1}, {"loss": 0.5}, "abc")
    m.log_run(f, {"lr": 0.2}, {"loss": 0.4}, "abc")
    rows = [json.loads(line) for line in f.read_text().splitlines()]
    assert [r["params"]["lr"] for r in rows] == [0.1, 0.2]
    assert rows[0]["data"] == "abc" and rows[1]["metrics"]["loss"] == 0.4


def test_best_run_is_the_lowest_loss(tmp_path):
    f = tmp_path / "runs.jsonl"
    for lr, loss in ((0.1, 0.5), (0.2, 0.1), (0.3, 0.9)):
        m.log_run(f, {"lr": lr}, {"loss": loss}, "d")
    assert m.best_run(f)["params"]["lr"] == 0.2


def test_the_logged_params_reproduce_the_logged_metric(tmp_path):
    f = tmp_path / "runs.jsonl"
    m.sweep(f, [0.05, 0.3])
    for row in m.read_runs(f):
        assert m.train(**row["params"])[-1] == row["metrics"]["loss"]


def test_a_diverging_run_is_logged_not_hidden(tmp_path):
    f = tmp_path / "runs.jsonl"
    m.sweep(f, m.LRS)
    rows = m.read_runs(f)
    assert len(rows) == len(m.LRS)
    worst, best = max(r["metrics"]["loss"] for r in rows), m.best_run(f)["metrics"]["loss"]
    assert worst > 1000 * best


def test_best_learning_rate_is_the_largest_stable_one(tmp_path):
    f = tmp_path / "runs.jsonl"
    m.sweep(f, m.LRS)
    assert m.best_run(f)["params"]["lr"] == 0.5


def test_every_run_records_the_hash_of_the_data_it_used(tmp_path):
    f = tmp_path / "runs.jsonl"
    m.sweep(f, [0.1])
    assert m.read_runs(f)[0]["data"] == m.digest(repr(m.make_data()).encode())


def test_same_bytes_get_the_same_version_and_changed_bytes_get_a_new_one():
    reg = m.Registry()
    assert reg.add("clf", b"weights-A") == 1
    assert reg.add("clf", b"weights-A") == 1
    assert reg.add("clf", b"weights-B") == 2
    assert reg.add("clf", b"weights-A") == 1  # the old version is still there


def test_one_changed_byte_gives_a_different_hash():
    assert m.digest(b"weights-A") != m.digest(b"weights-a")
    assert len(m.digest(b"x")) == 12


def test_registry_hands_back_the_hash_of_a_version():
    reg = m.Registry()
    reg.add("clf", b"one")
    reg.add("clf", b"two")
    assert reg.get("clf", 2) == m.digest(b"two")
    with pytest.raises(KeyError):
        reg.get("clf", 3)


def test_learning_rate_limit_is_two_over_the_largest_curvature():
    import numpy as np

    x = np.array(m.make_data()[0])
    lam = np.linalg.eigvalsh(2 * np.array([[np.mean(x * x), np.mean(x)], [np.mean(x), 1.0]])).max()
    assert round(2 / lam, 2) == 0.95
    assert m.train(0.9)[-1] < 0.1 * m.train(0.9)[0]
    assert m.train(1.0)[-1] > m.train(1.0)[0]
