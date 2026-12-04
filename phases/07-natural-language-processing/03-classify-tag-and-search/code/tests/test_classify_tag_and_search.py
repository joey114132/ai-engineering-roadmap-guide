# 레슨 07/03 테스트: 나이브 베이즈 분류, 같은 모델을 토큰마다 쓰는 개체 태깅, TF-IDF 검색 순위
import importlib.util
import math
import pathlib

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_cts", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

CLF = m.train(m.TRAIN)
TAG = m.train(m.TAG_TRAIN)


def test_classifier_gets_every_held_out_ticket_right():
    assert m.accuracy(CLF, m.TEST) == 6


def test_class_scores_turn_into_probabilities_that_sum_to_one():
    p = m.probs(CLF, "refund my card".split())
    assert abs(sum(p.values()) - 1) < 1e-9 and p["billing"] > 0.9


def test_an_unseen_word_never_zeroes_a_class():
    p = m.probs(CLF, "zebra".split())
    assert all(v > 0 for v in p.values()) and abs(sum(p.values()) - 1) < 1e-9


def test_words_only_seen_in_one_class_push_toward_it():
    assert m.predict(CLF, ["crashes"]) == "tech" and m.predict(CLF, ["invoice"]) == "billing"


def test_tagger_finds_a_new_city_and_a_new_person_it_never_saw():
    assert m.tag(TAG, "Lena moved to Oslo".split()) == ["PER", "O", "O", "LOC"]


def test_tagger_leaves_ordinary_words_untagged():
    assert set(m.tag(TAG, "the train left early".split())) == {"O"}


def test_the_tagging_names_are_new_to_the_model():
    assert "Lena" not in " ".join(m.TAGGED) and "Oslo" not in " ".join(m.TAGGED)


def test_idf_is_larger_for_a_rarer_word():
    idf = m.idf(m.DOCS)
    assert idf["refund"] > idf["the"]


def test_search_puts_the_matching_document_first():
    top = m.search("how do I get my money back refund", m.DOCS)[0][0]
    assert "refund" in m.DOCS[top]


def test_cosine_of_a_document_with_itself_is_one_and_disjoint_is_zero():
    assert abs(m.cos({"a": 1.0, "b": 2.0}, {"a": 1.0, "b": 2.0}) - 1) < 1e-12
    assert m.cos({"a": 1.0}, {"b": 1.0}) == 0


def test_a_query_with_no_known_word_matches_nothing():
    assert all(s == 0 for _, s in m.search("zebra", m.DOCS))


def test_word_match_search_misses_a_paraphrase():
    assert all(s == 0 for _, s in m.search("get my money back", m.DOCS))
