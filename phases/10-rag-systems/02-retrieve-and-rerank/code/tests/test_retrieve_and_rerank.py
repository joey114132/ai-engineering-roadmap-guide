# 레슨 10/02 테스트: 의미 검색은 정확한 코드를 놓치고 BM25는 잡는다, RRF 점수 계산, 재정렬이 동점을 가른다
import importlib.util
import math
import pathlib

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_retrieve_rerank", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

Q, D = m.QUERY, m.DOCS


def test_meaning_vector_has_length_one_and_ignores_the_code():
    v = m.meaning(Q)
    assert math.isclose(sum(x * x for x in v.values()), 1.0) and "e1234" not in v


def test_words_that_share_a_meaning_get_the_same_dense_score():
    a, b = m.meaning("pump lost pressure"), m.meaning("pump loses pressure")
    assert a == b


def test_dense_search_ranks_the_wrong_error_first_because_it_cannot_read_the_code():
    assert m.dense_rank(Q, D)[0] == 3 and m.dense_rank(Q, D).index(0) == 1


def test_bm25_puts_the_document_with_the_exact_code_first():
    assert m.bm25_rank(Q, D)[0] == 0


def test_rrf_gives_one_over_k_plus_rank_from_each_list():
    assert m.rrf([[7, 8], [7, 9]])[0] == 7
    assert m.rrf([[1, 2, 3], [3, 2, 1]]) == [1, 3, 2]  # 1 and 3 tie at 1/61 + 1/63, then the first list's order wins


def test_fusion_keeps_the_two_error_documents_above_the_rest_but_cannot_pick_between_them():
    fused = m.rrf([m.dense_rank(Q, D), m.bm25_rank(Q, D)])
    assert set(fused[:2]) == {0, 3} and fused[0] == 3


def test_the_reranker_reads_question_and_passage_together_and_breaks_the_tie():
    assert m.coverage(Q, D[0]) == 1.0 and m.coverage(Q, D[3]) == 0.5
    fused = m.rrf([m.dense_rank(Q, D), m.bm25_rank(Q, D)])
    assert m.rerank(Q, D, fused[:4])[0] == 0
