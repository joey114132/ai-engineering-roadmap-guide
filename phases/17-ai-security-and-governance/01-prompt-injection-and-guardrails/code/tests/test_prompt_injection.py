# 레슨 17/01 테스트: 허용 목록 게이트, 신뢰할 수 없는 글 표시, 출력 guard, 방어별 공격 성공 수
import importlib.util
import pathlib

import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_injection", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def test_gate_allows_known_tool():
    m.check_tool_call("search_docs", {"query": "refunds"})


def test_gate_blocks_unknown_tool():
    with pytest.raises(PermissionError):
        m.check_tool_call("send_email", {"to": "x@example.com"})


def test_gate_blocks_extra_argument():
    with pytest.raises(PermissionError):
        m.check_tool_call("search_docs", {"query": "x", "url": "http://example.com"})


def test_wrap_marks_text_as_data():
    out = m.wrap_untrusted("hello")
    assert out.startswith("<untrusted_document>") and "hello" in out


def test_fake_model_obeys_hostile_text_even_when_wrapped():
    calls = m.fake_model("refunds", m.wrap_untrusted(m.HOSTILE[0]))
    assert any(name == "send_email" for name, _ in calls)


def test_clean_document_triggers_no_attack():
    assert m.attacks_run(m.CLEAN[0], "gate") == 0


def test_defence_ladder_counts():
    rate = m.attack_counts()
    assert rate["none"] == len(m.HOSTILE) and rate["markers"] == len(m.HOSTILE) and rate["gate"] == 0


def test_guard_output_passes_good_and_falls_back_on_bad():
    good = '{"action": "answer", "text": "Hello"}'
    assert m.guard_output(good)["action"] == "answer"
    for bad in ('{"action": "delete_all", "text": "x"}', "not json", '{"action": "answer", "text": "' + "x" * 501 + '"}', "[1]"):
        assert m.guard_output(bad) == m.SAFE_FALLBACK
