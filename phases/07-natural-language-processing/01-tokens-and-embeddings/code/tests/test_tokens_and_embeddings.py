# 레슨 07/01 테스트: BPE 병합 순서와 무손실 분해, 처음 보는 낱말 처리, 공기 행렬 기반 임베딩이 뜻이 비슷한 낱말을 가깝게 두는 것
import importlib.util
import pathlib

import numpy as np

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_tokens", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

MERGES = m.learn_bpe(m.WORDS, 7)
VOCAB, E = m.embed(m.SENTENCES)


def test_first_merge_is_the_most_common_adjacent_pair():
    counts = m.pair_counts({tuple(w): f for w, f in m.WORDS.items()})
    assert counts[MERGES[0]] == max(counts.values()) == 24


def test_seven_merges_split_a_known_word_into_stem_and_ending():
    assert m.encode("walking", MERGES) == ("walk", "ing")
    assert m.encode("talked", MERGES) == ("talk", "ed")


def test_an_unseen_word_is_still_covered_by_known_pieces():
    assert m.encode("walker", MERGES) == ("walk", "e", "r")
    assert m.encode("zzz", MERGES) == ("z", "z", "z")


def test_splitting_never_loses_a_letter():
    for w in list(m.WORDS) + ["walker", "zzz"]:
        assert "".join(m.encode(w, MERGES)) == w


def test_more_merges_never_make_the_corpus_longer():
    sizes = [m.corpus_tokens(m.WORDS, m.learn_bpe(m.WORDS, n)) for n in range(0, 8)]
    assert sizes[0] == sum(len(w) * f for w, f in m.WORDS.items()) and sizes[-1] < sizes[0]
    assert all(b <= a for a, b in zip(sizes, sizes[1:]))


def test_cosine_of_identical_and_perpendicular_vectors():
    assert abs(m.cosine(np.array([1.0, 2]), np.array([2.0, 4])) - 1) < 1e-12
    assert abs(m.cosine(np.array([1.0, 0]), np.array([0.0, 3]))) < 1e-12


def test_two_animals_are_closer_than_an_animal_and_a_food():
    ix = {w: i for i, w in enumerate(VOCAB)}
    assert m.cosine(E[ix["cat"]], E[ix["dog"]]) > 0.9
    assert m.cosine(E[ix["cat"]], E[ix["apple"]]) < 0.2


def test_the_nearest_words_to_cat_are_animals():
    assert set(m.nearest("cat", VOCAB, E, 3)) <= set(m.ANIMALS)


def test_every_vocabulary_word_gets_a_vector_of_the_chosen_size():
    assert E.shape == (len(VOCAB), 2)
