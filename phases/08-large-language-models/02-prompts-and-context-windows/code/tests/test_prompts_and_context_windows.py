# 레슨 08/02 테스트: 프롬프트 점수, 컨텍스트 창 자르기, 오래된 사실이 사라지는 것과 고정해서 지키는 것
import importlib.util
import pathlib

import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_prompts_context", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

NOTE = "Customer order number is 4417 ."


def test_bare_and_polite_prompts_score_zero_and_the_strict_prompt_scores_all_three():
    assert m.score(m.PROMPTS["bare"]) == 0
    assert m.score(m.PROMPTS["polite"]) == 0
    assert m.score(m.PROMPTS["strict"]) == len(m.CASES) == 3


def test_best_prompt_is_the_one_with_the_highest_score():
    assert m.best_prompt() == "strict"


def test_fit_always_keeps_the_system_message_and_the_newest_message():
    msgs = m.chat()
    for budget in (10, 25, 40, 100):
        kept, used = m.fit(msgs, budget)
        assert kept[0] is msgs[0] and kept[-1] is msgs[-1]
        assert used <= budget


def test_fit_drops_the_oldest_messages_first_so_the_kept_ones_are_a_suffix():
    msgs = m.chat()
    kept, _ = m.fit(msgs, 40)
    assert kept[1:] == msgs[len(msgs) - (len(kept) - 1):]


def test_lesson_numbers_at_a_budget_of_forty_words():
    kept, used = m.fit(m.chat(), 40)
    assert (len(kept), used) == (6, 37)  # system 3 + four fillers of 7 + the question of 6
    assert m.chat()[1] not in kept


def test_the_order_number_is_lost_when_its_message_is_dropped_and_found_when_it_fits():
    msgs = m.chat()
    assert m.answer(m.fit(msgs, 40)[0]) == "I don't know"
    assert m.answer(m.fit(msgs, 200)[0]) == "4417"


def test_pinning_the_fact_in_the_system_message_survives_trimming():
    pinned = m.pin(m.chat(), NOTE)
    kept, used = m.fit(pinned, 40)
    assert m.chat()[1] not in kept and used <= 40
    assert m.answer(kept) == "4417"


def test_a_system_message_bigger_than_the_budget_is_an_error():
    with pytest.raises(ValueError, match="budget"):
        m.fit(m.chat(), 2)
