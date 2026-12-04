# 레슨 10/03 테스트: recall@k 와 MRR 손계산, 어휘가 달라 검색이 빗나가는 질문, 근거 없는 문장을 잡는 충실도 점수
import importlib.util
import math
import pathlib

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_rag_eval", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def test_recall_at_k_is_the_share_of_questions_whose_gold_passage_is_in_the_top_k():
    assert m.recall_at_k([1, 3, 5], 1) == 1 / 3
    assert m.recall_at_k([1, 3, 5], 3) == 2 / 3


def test_mrr_averages_one_over_the_rank_of_the_first_gold_passage():
    assert math.isclose(m.mrr([1, 3, 5]), (1 + 1 / 3 + 1 / 5) / 3)


def test_gold_rank_is_one_based_and_a_perfect_retriever_scores_one():
    q, gold, _ = m.QA[0]
    assert m.gold_rank(q, gold) >= 1
    assert m.recall_at_k([1, 1, 1], 1) == 1.0 and m.mrr([1, 1, 1]) == 1.0


def test_the_question_that_says_broken_misses_the_passage_that_says_damaged():
    q, gold, _ = next(x for x in m.QA if "broken" in x[0])
    assert m.gold_rank(q, gold) > 3


def test_a_sentence_copied_from_the_context_is_supported_and_a_made_up_one_is_not():
    ctx = m.CORPUS[0]
    assert m.supported(m.CORPUS[0], ctx) and not m.supported("Shipping is always free.", ctx)


def test_grounded_answers_score_one_and_the_chatty_answer_scores_lower():
    ev = m.evaluate()
    assert ev["faith_grounded"] == 1.0 and ev["faith_chatty"] < 1.0


def test_evaluate_reports_numbers_that_match_the_ranks_it_found():
    ev = m.evaluate()
    ranks = [m.gold_rank(q, g) for q, g, _ in m.QA]
    assert ev["ranks"] == ranks
    assert ev["recall@1"] == m.recall_at_k(ranks, 1) and math.isclose(ev["mrr"], m.mrr(ranks))


def test_a_faithful_answer_can_still_be_wrong_when_retrieval_ranked_the_wrong_passage_first():
    q, gold, _ = m.QA[0]
    top = m.rank(q)[0]
    ctx = " ".join(m.CORPUS[i] for i in m.rank(q)[:3])
    assert top != gold and m.faithfulness(m.CORPUS[top], ctx) == 1.0


def test_a_question_that_shares_no_word_scores_zero_everywhere():
    q = next(x[0] for x in m.QA if "broken" in x[0])
    assert not (m.words(q) & set().union(*(m.words(d) for d in m.CORPUS)))
