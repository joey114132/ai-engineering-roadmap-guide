# 레슨 11/02 테스트: 기억 검색의 관련도와 최신도, 파일 저장, 창 자르기, 계획의 순서와 재시도와 막힌 단계
import importlib.util
import pathlib

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_memory_planning", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def loaded():
    mem = m.Memory()
    for text, t in m.FACTS:
        mem.remember(text, t)
    return mem


def test_recall_returns_the_matching_fact_first_and_skips_unrelated_ones():
    got = loaded().recall("which language does the user prefer for scripts", now=4)
    assert got[0] == m.FACTS[0][0] and m.FACTS[1][0] not in got


def test_a_question_that_shares_no_word_recalls_nothing():
    assert loaded().recall("what is the capital of France", now=4) == []


def test_with_equal_relevance_the_newer_fact_wins():
    mem = m.Memory()
    mem.remember("The user prefers tea", 1)
    mem.remember("The user prefers coffee", 9)
    assert mem.recall("what does the user prefer", now=10)[0] == "The user prefers coffee"


def test_saved_memory_survives_a_new_run_and_an_unsaved_one_does_not(tmp_path):
    path = tmp_path / "memory.json"
    loaded().save(path)
    q = "which language does the user prefer for scripts"
    assert m.Memory.load(path).recall(q, now=4)[0] == m.FACTS[0][0]
    assert m.Memory().recall(q, now=4) == []


def test_the_window_keeps_the_newest_messages_that_fit_the_word_budget():
    msgs = ["one two three", "four five", "six seven eight nine"]
    assert m.window(msgs, 6) == ["four five", "six seven eight nine"]
    assert m.window(msgs, 3) == []


def test_the_plan_runs_every_step_after_the_steps_it_needs():
    trace = m.run_plan(m.PLAN, m.actions(fail_train=0))
    order = [s for s, _, st in trace if st == "ok"]
    assert all(order.index(d) < order.index(s) for s, deps in m.PLAN.items() for d in deps)


def test_a_flaky_step_fails_once_then_succeeds_on_the_retry_and_report_runs_last():
    trace = m.run_plan(m.PLAN, m.actions(fail_train=1), retries=1)
    assert [(s, a, st) for s, a, st in trace if s == "train"] == [("train", 1, "fail"), ("train", 2, "ok")]
    assert trace[-1] == ("report", 1, "ok")


def test_a_step_that_keeps_failing_blocks_what_depends_on_it_but_not_the_other_branch():
    trace = m.run_plan(m.PLAN, m.actions(fail_train=9), retries=1)
    status = {s: st for s, _, st in trace}
    assert status["train"] == "fail" and status["report"] == "skipped" and status["stats"] == "ok"
