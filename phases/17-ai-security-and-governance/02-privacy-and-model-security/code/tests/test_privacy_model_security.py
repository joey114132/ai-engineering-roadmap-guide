# 레슨 17/02 테스트: 정규식 redaction 의 적중과 오탐과 누락, pickle 이 불러올 때 코드를 실행하는 것, 전역을 거절하는 로더
import contextlib
import importlib.util
import io
import pathlib
import pickle

import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_privacy", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def test_redact_hides_email_and_phone():
    out = m.redact("Mail jane.doe@example.com or call +82 10-1234-5678.")
    assert "jane.doe" not in out and "1234" not in out and "[EMAIL]" in out and "[PHONE]" in out


def test_redact_damages_a_date():
    assert m.redact("Order 12 shipped on 2026-01-02") == "Order 12 shipped on [PHONE]"


def test_redact_misses_names_and_addresses():
    assert m.redact("Jane Kim, 12 Oak Street") == "Jane Kim, 12 Oak Street"


def test_score_counts():
    s = m.score()
    assert (s["caught"], s["missed"], s["false_hits"]) == (4, 2, 2)


def test_score_totals_match_truth():
    s = m.score()
    assert s["caught"] + s["missed"] == sum(len(t) for _, t in m.LOGS)


def test_pickle_runs_code_while_loading():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        pickle.loads(m.evil_blob())
    assert "code ran while loading" in buf.getvalue()


def test_safe_loads_refuses_code_and_keeps_numbers():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), pytest.raises(pickle.UnpicklingError):
        m.safe_loads(m.evil_blob())
    assert buf.getvalue() == ""
    assert m.safe_loads(pickle.dumps({"w": [1.0, 2.5]})) == {"w": [1.0, 2.5]}
