# 레슨 09/01 테스트: top-k 와 top-p 가 남기는 낱말, 탐욕 디코딩의 반복, 걸러도 확률 합이 1 인 것
import importlib.util
import math
import pathlib
import random

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_sampling", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

P = m.softmax(m.LOGITS)


def test_probabilities_add_to_one_and_are_sorted_like_the_scores():
    assert math.isclose(sum(P), 1.0)
    assert P == sorted(P, reverse=True)


def test_top_k_keeps_exactly_k_words_and_renormalizes():
    for k in (1, 3, 5):
        q = m.top_k(P, k)
        assert m.n_kept(q) == k and math.isclose(sum(q), 1.0)
    q = m.top_k(P, 3)
    assert math.isclose(q[0] / q[1], P[0] / P[1])  # kept words keep their ratios


def test_top_p_keeps_the_fewest_words_whose_probabilities_reach_p():
    cum = [sum(P[:i + 1]) for i in range(len(P))]
    for want in (0.5, 0.8, 0.9, 0.99):
        n = m.n_kept(m.top_p(P, want))
        assert cum[n - 1] >= want and (n == 1 or cum[n - 2] < want)
    assert m.n_kept(m.top_p(P, 0.9)) == 5


def test_top_p_edges_keep_the_best_word_and_p_of_one_keeps_everything():
    assert m.n_kept(m.top_p(P, 0.01)) == 1 and m.top_p(P, 0.01)[0] == 1.0
    assert m.n_kept(m.top_p(P, 1.0)) == len(P)


def test_the_unlikely_tail_gets_zero_probability_and_survivors_gain():
    q = m.top_p(P, 0.9)
    assert q[-1] == 0.0 and q[-2] == 0.0 and q[0] > P[0]


def test_top_p_adapts_to_a_sharp_or_flat_distribution_but_top_k_does_not():
    sharp, flat = m.softmax(m.LOGITS, 0.5), m.softmax(m.LOGITS, 2.0)
    assert m.n_kept(m.top_p(sharp, 0.9)) < m.n_kept(m.top_p(flat, 0.9))
    assert m.n_kept(m.top_k(sharp, 3)) == m.n_kept(m.top_k(flat, 3)) == 3


def test_greedy_decoding_loops_while_top_p_sampling_varies():
    g = m.generate(30, greedy=True)
    assert g[:6] == ["the", "cat", "the", "cat", "the", "cat"]
    greedy_rate = m.repeat_rate(g)
    rates = [m.repeat_rate(m.generate(30, p=0.9, seed=s)) for s in range(20)]
    assert greedy_rate > 0.9 and sum(rates) / len(rates) < greedy_rate - 0.2


def test_top_k_of_one_is_greedy_and_sampling_follows_the_filtered_probabilities():
    assert m.generate(12, k=1, seed=5) == m.generate(12, greedy=True)
    q = m.top_p(P, 0.9)
    draws = random.Random(2).choices(range(len(q)), q, k=6000)
    assert all(abs(draws.count(i) / 6000 - x) < 0.03 for i, x in enumerate(q))
