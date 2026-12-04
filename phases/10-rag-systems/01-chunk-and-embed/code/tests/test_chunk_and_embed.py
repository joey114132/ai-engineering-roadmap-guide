# 레슨 10/01 테스트: 줄바꿈 정리, 두 청크 방식이 문장을 자르는 횟수, 임베딩 정규화와 코사인 점수
import importlib.util
import math
import pathlib

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_chunk_embed", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

TEXT = m.clean(m.RAW)


def test_clean_rejoins_hyphenated_words_and_flattens_line_breaks():
    assert m.clean("week-\ndays are\nbusy.") == "weekdays are busy."


def test_fixed_chunks_overlap_and_cover_the_whole_text():
    spans = m.fixed_chunks(TEXT, 60, 10)
    assert spans[0][0] == 0 and spans[-1][1] == len(TEXT)
    assert all(b[0] == a[0] + 50 for a, b in zip(spans, spans[1:]))
    assert all(e - s <= 60 for s, e in spans)


def test_fixed_chunks_cut_sentences_but_sentence_chunks_never_do():
    assert m.cut_count(TEXT, m.fixed_chunks(TEXT, m.SIZE, m.OVERLAP)) >= 2
    assert m.cut_count(TEXT, m.sentence_chunks(TEXT, m.SIZE)) == 0


def test_sentence_chunks_stay_within_the_size_limit():
    assert all(e - s <= m.SIZE for s, e in m.sentence_chunks(TEXT, m.SIZE))


def test_embedding_is_a_unit_vector_and_the_same_every_run():
    v = m.embed("Members may borrow books.")
    assert math.isclose(math.sqrt(sum(x * x for x in v)), 1.0)
    assert v == m.embed("Members may borrow books.")


def test_similar_sentences_score_higher_than_unrelated_ones():
    q = m.embed("how many books can a member borrow")
    assert m.cosine(q, m.embed("Members may borrow six books.")) > m.cosine(q, m.embed("The reading room is quiet."))


def test_the_chunk_that_keeps_the_answer_sentence_whole_scores_higher():
    ans = m.answer_span(TEXT)
    fixed = m.top_chunk(TEXT, m.QUERY, m.fixed_chunks(TEXT, m.SIZE, m.OVERLAP))
    whole = m.top_chunk(TEXT, m.QUERY, m.sentence_chunks(TEXT, m.SIZE))
    assert not (fixed[0][0] <= ans[0] and ans[1] <= fixed[0][1])
    assert whole[0][0] <= ans[0] and ans[1] <= whole[0][1]
    assert whole[1] > fixed[1]
