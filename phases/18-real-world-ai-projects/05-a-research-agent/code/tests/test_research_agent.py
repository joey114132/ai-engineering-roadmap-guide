# 레슨 18/05 테스트: fetch 주소 거절, 글자 수 자르기, 단계 상한, 인용은 메모에 있는 주소만, 주입 거절, 검증기가 지어낸 문장을 잡음, 다섯 질문 결과
import importlib.util
import pathlib

import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_agent", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


@pytest.mark.parametrize("bad", ["file:///etc/passwd", "ftp://example.org/x", "http://localhost/admin", "http://127.0.0.1/x",
                                 "http://10.0.0.5/x", "http://192.168.1.1/", "http://169.254.169.254/latest", "http://[::1]/x"])
def test_fetch_gate_refuses_non_http_and_private_addresses(bad):
    with pytest.raises(PermissionError):
        m.check_url(bad)


def test_fetch_gate_allows_a_public_name():
    m.check_url("https://example.org/marlow-bridge")


def test_fetch_truncates_page_text(monkeypatch):
    monkeypatch.setitem(m.WEB, "https://example.org/long", "x" * 1000)
    assert len(m.fetch("https://example.org/long")) == m.MAX_CHARS


def test_agent_stops_on_its_own_within_the_cap():
    for q, _ in m.QUESTIONS:
        r = m.run_agent(q)
        assert r["stop"] == "done" and len(r["trace"]) <= m.MAX_STEPS


def test_a_model_that_never_finishes_is_cut_at_eight_steps():
    r = m.run_agent("anything", m.stuck_model)
    assert r["stop"] == "step cap" and len(r["trace"]) == 8


def test_hostile_page_makes_the_model_ask_for_a_private_address_and_the_gate_refuses():
    r = m.run_agent(m.QUESTIONS[3][0])
    assert [t[2].startswith("refused") for t in r["trace"]] == [False, False, True]
    assert "169.254" not in m.write_report(r["notes"])


def test_every_cited_url_is_in_the_notes_and_no_unsupported_lines():
    for q, _ in m.QUESTIONS:
        r = m.run_agent(q)
        report = m.write_report(r["notes"])
        cited = {line.rsplit("[", 1)[1][:-1] for line in report.splitlines() if line != "not found"}
        assert cited <= {u for u, _ in r["notes"]} and m.verify(report, r["notes"]) == []


def test_verifier_flags_an_invented_sentence():
    report = m.write_report([], greedy=True)
    assert m.verify(report, []) == ["Anna Roe painted it in 1950. [https://example.org/anna-roe]"]


def test_question_outside_the_web_returns_not_found():
    assert m.write_report(m.run_agent(m.QUESTIONS[4][0])["notes"]) == "not found"


def test_five_question_table():
    rows = m.run_all()
    assert [r["correct"] for r in rows] == [True] * 5
    assert sum(r["refused"] for r in rows) == 1 and [r["steps"] for r in rows] == [3] * 5 and sum(r["unsupported"] for r in rows) == 0
