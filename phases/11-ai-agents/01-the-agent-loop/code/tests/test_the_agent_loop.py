# 레슨 11/01 테스트: 함수에서 만든 스키마, 도구 호출 검증, 에이전트 루프가 답을 내는 것과 단계 제한이 멈추는 것, JSONL 로그
import importlib.util
import json
import pathlib

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_agent_loop", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def test_schema_is_built_from_the_function_signature():
    s = m.schema(m.weather)
    assert s["name"] == "weather" and s["parameters"]["required"] == ["city"]
    assert s["parameters"]["properties"]["city"]["type"] == "string"
    assert s["parameters"]["properties"]["celsius"]["type"] == "boolean"


def test_a_valid_call_runs_the_tool():
    assert m.call("weather", {"city": "Oslo", "celsius": True}) == "Oslo: 3 C"
    assert m.call("add", {"a": 2, "b": 3}) == "5"


def test_bad_calls_come_back_as_error_text_instead_of_raising():
    assert m.call("weather", {}).startswith("error") and "city" in m.call("weather", {})
    assert m.call("add", {"a": "2", "b": 3}).startswith("error")
    assert m.call("add", {"a": True, "b": 1}).startswith("error")  # True is an int in Python but not a number here
    assert m.call("teleport", {}).startswith("error")


def test_the_loop_reads_each_result_and_finishes_in_three_model_turns():
    r = m.run(m.TASK, m.scripted_model)
    assert r["steps"] == 3 and not r["stopped"] and "Rome" in r["answer"]


def test_a_model_that_never_stops_is_cut_off_by_the_step_limit():
    log = []
    r = m.run(m.TASK, m.stuck_model, max_steps=4, log=log)
    assert r["stopped"] and r["steps"] == 4 and len(log) == 4


def test_every_log_line_is_json_with_the_step_the_call_and_the_result():
    log = []
    m.run(m.TASK, m.scripted_model, log=log)
    rows = [json.loads(line) for line in m.to_jsonl(log).splitlines()]
    assert [r["step"] for r in rows] == [1, 2] and all({"tool", "args", "observation"} <= r.keys() for r in rows)
    assert rows[1]["observation"] == "Rome: 14 C"
