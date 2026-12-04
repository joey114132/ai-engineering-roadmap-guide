# 레슨 12/01 테스트: 체인은 한 줄로만 가고, 그래프는 검사 결과에 따라 되돌아가며 세 핵심어를 모두 채운다
import importlib.util
import pathlib

import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_chains_graphs", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

Q = "how does a vector index find chunks for a query"


def test_pipe_runs_left_step_first():
    f, g = m.Step(lambda x: x + 1), m.Step(lambda x: x * 10)
    assert (f | g)(2) == 30 and (g | f)(2) == 21


def test_retrieve_picks_the_sentence_sharing_most_words():
    assert m.retrieve(m.SENTS, Q) == m.SENTS[0]
    assert m.retrieve(m.SENTS, "embedded") == m.SENTS[1]


def test_a_chain_runs_each_step_once_and_stops_with_two_keys_missing():
    nodes = m.make_nodes(m.SENTS)
    out = (m.Step(nodes["draft"]) | m.Step(nodes["check"]))({"question": Q})
    assert out["missing"] == ["embedded", "nearest"]


def test_the_graph_loops_back_until_nothing_is_missing():
    state, trace = m.run_graph(m.make_nodes(m.SENTS), m.EDGES, {"question": Q}, "draft")
    assert [n for n, _ in trace] == ["draft", "check", "revise", "check", "revise", "check"]
    assert state["missing"] == [] and len(state["answer"]) == 3


def test_every_trace_entry_keeps_its_own_state():
    _, trace = m.run_graph(m.make_nodes(m.SENTS), m.EDGES, {"question": Q}, "draft")
    assert [len(s["answer"]) for _, s in trace] == [1, 1, 2, 2, 3, 3]
    assert m.covered(trace[0][1]["answer"]) == 1 and m.covered(trace[-1][1]["answer"]) == 3


def test_a_graph_that_never_ends_is_stopped():
    with pytest.raises(RuntimeError, match="max_steps"):
        m.run_graph({"a": lambda s: s}, {"a": "a"}, {}, "a", max_steps=5)


def test_a_condition_on_the_state_picks_the_next_node():
    nodes = {"start": lambda s: s, "big": lambda s: {**s, "hit": "big"}, "small": lambda s: {**s, "hit": "small"}}
    edges = {"start": lambda s: "big" if s["n"] > 3 else "small", "big": "END", "small": "END"}
    assert m.run_graph(nodes, edges, {"n": 9}, "start")[0]["hit"] == "big"
    assert m.run_graph(nodes, edges, {"n": 1}, "start")[0]["hit"] == "small"
