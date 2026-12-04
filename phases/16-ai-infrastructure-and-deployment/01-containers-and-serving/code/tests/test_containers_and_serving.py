# 레슨 16/01 테스트: 배치 비용, 과부하일 때 지연이 쌓이는 것, max_wait 상한, 복제본 수, 준비되지 않은 복제본
import importlib.util
import pathlib

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_containers_serving", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

A = m.arrivals()


def test_arrivals_are_sorted_and_repeat_for_the_same_seed():
    assert A == sorted(A) and A == m.arrivals() and len(A) == 600


def test_a_lone_request_costs_setup_plus_one_item():
    lat, sizes = m.simulate([0.0], max_batch=1, max_wait=0)
    assert lat == [m.cost(1)] == [m.SETUP + m.PER_ITEM] and sizes == [1]


def test_a_batch_costs_less_per_request_than_single_requests():
    assert m.cost(8) / 8 < m.cost(1) / 2


def test_without_batching_an_overloaded_server_gets_slower_and_slower():
    lat, _ = m.simulate(A, max_batch=1, max_wait=0)
    assert lat[-1] > 20 * lat[0] and lat[-1] > 2000


def test_batching_keeps_the_same_load_under_control():
    lat, sizes = m.simulate(A, max_batch=8, max_wait=10)
    assert m.pct(lat, 95) < 150 and max(sizes) <= 8 and sum(sizes) == len(A)


def test_a_lone_request_waits_at_most_max_wait_for_company():
    lat, sizes = m.simulate([0.0], max_batch=8, max_wait=10)
    assert sizes == [1] and lat[0] == 10 + m.cost(1)


def test_a_full_batch_does_not_wait_for_max_wait():
    lat, sizes = m.simulate([0.0] * 8, max_batch=8, max_wait=1000)
    assert sizes == [8] and max(lat) == m.cost(8)


def test_a_second_replica_removes_the_queue_without_batching():
    one, _ = m.simulate(A, max_batch=1, max_wait=0)
    two, _ = m.simulate(A, max_batch=1, max_wait=0, replicas=2)
    assert m.pct(two, 95) < m.pct(one, 95) / 10


def test_traffic_waits_while_the_only_replica_loads_its_model():
    lat, _ = m.simulate([0.0], max_batch=1, max_wait=0, ready_at=[1000.0])
    assert lat[0] == 1000 + m.cost(1)
    lat2, _ = m.simulate([0.0], max_batch=1, max_wait=0, replicas=2, ready_at=[1000.0, 0.0])
    assert lat2[0] == m.cost(1)


def test_the_numbers_quoted_in_the_lesson():
    runs = {"one": dict(max_batch=1, max_wait=0), "batch": dict(max_batch=8, max_wait=10), "two": dict(max_batch=1, max_wait=0, replicas=2)}
    p95 = {k: round(m.pct(m.simulate(A, **kw)[0], 95)) for k, kw in runs.items()}
    assert p95 == {"one": 4486, "batch": 72, "two": 78}
    assert 1000 / m.cost(1) == 40 and round(8 / m.cost(8) * 1000) == 133


def test_at_one_hundred_a_second_only_batching_keeps_up():
    a = m.arrivals(100, 1000)
    batched, _ = m.simulate(a, max_batch=8, max_wait=10)
    two, _ = m.simulate(a, max_batch=1, max_wait=0, replicas=2)
    assert m.pct(batched, 95) < 200 < 1000 < m.pct(two, 95)
