# 레슨 07/02 테스트: 어텐션 가중치의 성질(합 1, 정렬된 키 선택, 스케일, 마스크, 순서 처리)과 트랜스포머 블록의 잔차 연결
import importlib.util
import pathlib

import numpy as np

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_attention", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def test_weights_are_a_probability_distribution_for_every_query():
    _, w = m.attention(m.query(40)[None], m.K, m.K, scale=3.0)
    assert np.isclose(w.sum(), 1) and (w >= 0).all()


def test_a_query_pointing_at_cat_puts_most_weight_on_cat():
    _, w = m.attention(m.query(0)[None], m.K, m.K, scale=3.0)
    assert m.WORDS[int(np.argmax(w))] == "cat" and w.max() > 0.3


def test_a_query_pointing_at_the_furniture_side_picks_a_furniture_word():
    _, w = m.attention(m.query(215)[None], m.K, m.K, scale=3.0)
    assert m.WORDS[int(np.argmax(w))] == "sofa"


def test_larger_scale_sharpens_the_weights_toward_one_word():
    tops = [m.attention(m.query(0)[None], m.K, m.K, scale=s)[1].max() for s in (0.5, 1, 3, 20)]
    assert all(b > a for a, b in zip(tops, tops[1:])) and tops[-1] > 0.9


def test_dividing_by_sqrt_d_keeps_scores_at_unit_size():
    rng = np.random.default_rng(0)
    q, k = rng.normal(size=(2000, 64)), rng.normal(size=(2000, 64))
    raw = (q * k).sum(1)
    assert 50 < raw.var() < 80 and 0.8 < (raw / 8).var() < 1.25


def test_causal_mask_blocks_the_future():
    x = np.random.default_rng(1).normal(size=(5, 4))
    _, w = m.attention(x, x, x, mask=m.causal_mask(5))
    assert np.allclose(np.triu(w, 1), 0) and np.isclose(w[0, 0], 1)


def test_without_positions_shuffling_the_tokens_just_shuffles_the_outputs():
    x = np.random.default_rng(2).normal(size=(5, 4))
    p = np.array([3, 0, 4, 1, 2])
    assert np.allclose(m.attention(x, x, x)[0][p], m.attention(x[p], x[p], x[p])[0])


def test_position_codes_make_order_matter():
    x = np.random.default_rng(2).normal(size=(5, 4))
    p = np.array([3, 0, 4, 1, 2])
    a = m.attention(*(x + m.positions(5, 4),) * 3)[0][p]
    b = m.attention(*(x[p] + m.positions(5, 4),) * 3)[0]
    assert not np.allclose(a, b)


def test_output_is_a_mix_of_the_values_so_it_stays_inside_their_range():
    out, _ = m.attention(m.query(100)[None], m.K, m.K, scale=2.0)
    assert (out >= m.K.min(0) - 1e-12).all() and (out <= m.K.max(0) + 1e-12).all()


def test_block_keeps_the_shape_and_passes_the_input_through_when_weights_are_zero():
    x = np.random.default_rng(3).normal(size=(6, 8))
    P = m.init_block(8)
    assert m.block(x, P).shape == x.shape
    assert np.allclose(m.block(x, {k: 0 * v for k, v in P.items()}), x)
