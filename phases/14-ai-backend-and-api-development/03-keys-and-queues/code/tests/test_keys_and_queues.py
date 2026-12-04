# 레슨 14/03 테스트: API 키는 해시로만 저장하고 401 과 403 을 가르며, sqlite 작업 큐는 임대와 재시도로 중간에 죽은 작업을 되살린다
import importlib.util
import pathlib

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_keys", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def store_for(key, scope="read"):
    return {m.hash_key(key): scope}


def test_new_keys_are_long_unique_and_hash_to_64_hex_characters():
    a, b = m.make_key(), m.make_key()
    assert a != b and a.startswith("sk-") and len(a) >= 30
    assert len(m.hash_key(a)) == 64 and m.hash_key(a) == m.hash_key(a) != m.hash_key(b)


def test_the_store_holds_only_the_hash_never_the_key():
    key = m.make_key()
    store = store_for(key)
    assert key not in store and key not in "".join(store)


def test_missing_or_wrong_key_is_401_and_right_key_is_200():
    key = m.make_key()
    store = store_for(key)
    assert m.authorize(store, "GET", None) == 401
    assert m.authorize(store, "GET", "sk-nope") == 401
    assert m.authorize(store, "GET", key) == 200


def test_a_valid_read_key_on_a_write_method_is_403_not_401():
    key = m.make_key()
    assert m.authorize(store_for(key, "read"), "POST", key) == 403
    assert m.authorize(store_for(key, "write"), "POST", key) == 200


def test_jobs_are_claimed_oldest_first_and_not_twice_while_leased(tmp_path):
    c = m.open_db(tmp_path / "q.db")
    a, b = m.enqueue(c, "one"), m.enqueue(c, "two")
    assert m.claim(c, 0.0)[:2] == (a, "one")
    assert m.claim(c, 1.0)[:2] == (b, "two")
    assert m.claim(c, 2.0) is None


def test_an_expired_lease_makes_the_job_claimable_again_with_tries_counted(tmp_path):
    c = m.open_db(tmp_path / "q.db")
    j = m.enqueue(c, "x")
    assert m.claim(c, 0.0, lease=5.0) == (j, "x", 1)
    assert m.claim(c, 4.9) is None
    assert m.claim(c, 5.0) == (j, "x", 2)


def test_finished_jobs_are_never_claimed_again(tmp_path):
    c = m.open_db(tmp_path / "q.db")
    j = m.enqueue(c, "x")
    m.claim(c, 0.0)
    m.finish(c, j)
    assert m.claim(c, 100.0) is None and m.counts(c) == {"done": 1}


def test_a_job_that_keeps_failing_goes_dead_after_three_tries(tmp_path):
    c = m.open_db(tmp_path / "q.db")
    j = m.enqueue(c, "x")
    assert [m.claim(c, t * 10.0)[2] for t in range(3)] == [1, 2, 3]
    assert m.claim(c, 30.0) is None and m.counts(c) == {"dead": 1}


def test_a_crash_loses_four_of_six_jobs_in_memory_but_none_in_the_database(tmp_path):
    done_mem, counts, tries = m.simulate(tmp_path / "q.db")
    assert done_mem == 2 and counts == {"done": 6} and tries == 2
