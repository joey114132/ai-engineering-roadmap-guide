# 레슨 11/03 테스트: MCP 모양의 JSON-RPC 서버(tools/list, tools/call, 오류 구분)와 작성자와 검토자의 세 라운드 제한
import importlib.util
import pathlib

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_many_agents", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def rpc(method, params=None, id=7):
    return m.handle({"jsonrpc": "2.0", "id": id, "method": method, **({"params": params} if params else {})})


def test_tools_list_describes_every_tool_with_an_input_schema():
    r = rpc("tools/list")
    assert r["jsonrpc"] == "2.0" and r["id"] == 7
    t = {x["name"]: x for x in r["result"]["tools"]}
    assert set(t) == {"find_fact", "count_words"} and t["find_fact"]["inputSchema"]["required"] == ["topic"]
    assert all(x["description"] for x in t.values())


def test_tools_call_returns_text_content_and_is_error_false():
    r = rpc("tools/call", {"name": "count_words", "arguments": {"text": "one two three"}})
    assert r["result"] == {"content": [{"type": "text", "text": "3"}], "isError": False}


def test_a_tool_that_fails_is_a_result_with_is_error_true_not_a_protocol_error():
    r = rpc("tools/call", {"name": "find_fact", "arguments": {"topic": "volcanoes"}})
    assert "error" not in r and r["result"]["isError"] is True and "volcanoes" in r["result"]["content"][0]["text"]


def test_unknown_tool_and_unknown_method_are_protocol_errors_with_standard_codes():
    assert rpc("tools/call", {"name": "teleport", "arguments": {}})["error"]["code"] == -32602
    assert rpc("tools/delete")["error"]["code"] == -32601


def test_the_critic_lists_each_broken_rule_and_passes_a_good_draft():
    assert len(m.critic("Here is a long friendly note about the sea and its rhythm")) == 2
    assert m.critic("Tides follow the Moon's pull") == []


def test_the_writer_fixes_its_draft_from_feedback_and_is_accepted_in_two_rounds():
    r = m.refine(m.TASK, m.scripted_writer)
    assert r["accepted"] and r["rounds"] == 2 and len(r["history"]) == 2 and len(r["history"][0]["problems"]) == 2


def test_a_writer_that_ignores_feedback_is_stopped_at_the_round_limit():
    r = m.refine(m.TASK, m.stubborn_writer, max_rounds=3)
    assert not r["accepted"] and r["rounds"] == 3
