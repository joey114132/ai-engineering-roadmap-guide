# 레슨 18/01 테스트: 기록 자르기, 가짜 모델의 기억, 스트리밍, JSON 로그, 고정한 사실이 잘린 뒤에도 남는 것
import importlib.util
import json
import pathlib

import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_chatbot", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def msgs(*sizes):
    return [{"role": "user", "content": "x" * s} for s in sizes]


def test_trim_keeps_newest_that_fit():
    assert [len(x["content"]) for x in m.trim_history(msgs(50, 30, 20), 60)] == [30, 20]


def test_trim_keeps_everything_when_it_fits():
    assert len(m.trim_history(msgs(10, 10), 100)) == 2


def test_stream_yields_words_that_join_back():
    assert "".join(m.stream("Your name is Mina.")) == "Your name is Mina."
    assert len(list(m.stream("a b c"))) == 3


def test_model_remembers_within_history():
    h = [{"role": "user", "content": "Hi, my name is Mina."}, {"role": "user", "content": "What is my name?"}]
    assert m.fake_model("", h) == "Your name is Mina."


def test_without_pin_the_name_is_forgotten_after_trimming():
    run = m.run_demo(pin=False)
    assert run[-1]["reply"] == "I do not know your name." and run[-1]["kept"] < len(m.TURNS) * 2 - 1


def test_pinned_fact_survives_trimming():
    assert m.run_demo(pin=True)[-1]["reply"] == "Your name is Mina."


def test_every_turn_logs_a_json_line_with_sizes():
    rows = m.run_demo(pin=False)
    assert len(rows) == len(m.TURNS)
    d = json.loads(rows[0]["log"])
    assert {"turn", "kept", "chars_in", "chars_out", "latency_ms"} <= set(d)
    assert all(r["chars_in"] <= m.MAX_CHARS + len(m.TURNS[-1]) for r in rows)
