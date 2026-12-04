# 레슨 02/01 테스트: dict 낱말 세기, 직접 만든 heap, 상위 k 개 뽑기, 리스트 탐색 비용, dataclass 항목
import dataclasses
import heapq
import importlib.util
import pathlib
import random

import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_structures", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def test_count_words_uses_a_dict_and_lowercases():
    assert m.count_words(["The", "model", "the", "text"]) == {"the": 2, "model": 1, "text": 1}


def test_heap_pops_in_sorted_order_like_the_standard_library():
    nums = random.Random(1).sample(range(1000), 200)
    h = m.Heap()
    for n in nums:
        h.push(n)
    out = [h.pop() for _ in range(len(nums))]
    ref = list(nums)
    heapq.heapify(ref)
    assert out == sorted(nums) == [heapq.heappop(ref) for _ in range(len(nums))]


def test_heap_peek_is_the_smallest_and_empty_pop_fails():
    h = m.Heap()
    for n in (5, 2, 8, 1):
        h.push(n)
    assert h.peek() == 1 and len(h) == 4
    with pytest.raises(IndexError):
        m.Heap().pop()


def test_top_k_orders_by_count_then_alphabet():
    words = "b a c a b a d c".split()
    assert m.top_k(words, 3) == [("a", 3), ("b", 2), ("c", 2)]
    assert m.top_k(words, 10) == [("a", 3), ("b", 2), ("c", 2), ("d", 1)]


def test_top_k_matches_a_full_sort_on_random_text():
    rng = random.Random(7)
    words = [rng.choice("abcdefghij") * rng.randint(1, 2) for _ in range(500)]
    counts = m.count_words(words)
    ref = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:5]
    assert m.top_k(words, 5) == ref


def test_a_list_scan_needs_one_step_per_item_but_a_dict_needs_one_lookup():
    pairs = [(f"w{i}", i) for i in range(1000)]
    assert m.scan_steps(pairs, "w999") == 1000 and m.scan_steps(pairs, "w0") == 1
    assert m.scan_steps(pairs, "missing") == 1000
    assert dict(pairs)["w999"] == 999


def test_an_entry_is_a_frozen_dataclass_that_ranks_lower_counts_first():
    e = m.Entry(2, "b")
    assert dataclasses.is_dataclass(e)
    with pytest.raises(dataclasses.FrozenInstanceError):
        e.count = 3
    assert m.Entry(1, "z") < m.Entry(2, "a") and m.Entry(2, "b") < m.Entry(2, "a")


def test_stream_ends_with_the_same_ranking_as_top_k():
    words = m.TEXT.split()
    snaps = m.stream_top(words, 4)
    assert len(snaps) == len(words) and snaps[-1] == m.top_k(words, 4)
    assert snaps[0] == [(words[0], 1)]
