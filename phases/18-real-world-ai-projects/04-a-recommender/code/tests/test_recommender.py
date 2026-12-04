# 레슨 18/04 테스트: held-out 분리, 본 항목 제외, 콜드 스타트 대체, 세 방법의 적중 수, 여러 시드에서 아이템 유사도가 인기 순위를 이김
import importlib.util
import pathlib

import numpy as np

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_recsys", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def test_split_removes_exactly_one_like_per_held_user():
    likes = m.make_likes()
    train, held = m.split(likes)
    users = np.flatnonzero(held >= 0)
    assert len(users) == 289
    assert (likes[users].sum(axis=1) - train[users].sum(axis=1) == 1).all()
    assert (likes[users, held[users]] == 1).all() and (train[users, held[users]] == 0).all()


def test_data_is_deterministic():
    assert (m.make_likes(3) == m.make_likes(3)).all() and not (m.make_likes(3) == m.make_likes(4)).all()


def test_never_recommends_a_liked_item():
    train, _ = m.split(m.make_likes())
    for scores in (m.popularity(train), m.item_item(train), m.svd(train)):
        top = m.top_k(scores, train)
        assert top.shape == (300, 10) and all(train[u, top[u]].sum() == 0 for u in range(300))


def test_user_without_likes_falls_back_to_popularity():
    train, _ = m.split(m.make_likes())
    train[0] = 0
    assert (m.top_k(m.item_item(train), train)[0] == m.top_k(m.popularity(train), train)[0]).all()


def test_hit_counts_for_the_three_methods():
    train, held = m.split(m.make_likes())
    hits = [round(m.hit_rate(f(train), train, held) * 289) for f in (m.popularity, m.item_item, m.svd)]
    assert hits == [126, 174, 119]


def test_item_item_beats_popularity_on_five_seeds():
    for seed in range(5):
        r = m.compare(seed)
        assert r["item_item"] > r["popularity"] + 0.1


def test_plain_svd_does_not_beat_the_baseline():
    r = m.compare()
    assert r["svd"] < r["popularity"]


def test_hit_counts_at_top_5_and_top_20():
    train, held = m.split(m.make_likes())
    for k, want in ((5, [102, 104, 81]), (20, [166, 236, 179])):
        assert [round(m.hit_rate(f(train), train, held, k) * 289) for f in (m.popularity, m.item_item, m.svd)] == want
