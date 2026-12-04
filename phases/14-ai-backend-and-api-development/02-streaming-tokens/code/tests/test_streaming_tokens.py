# 레슨 14/02 테스트: SSE 로 토큰을 흘려보내는 형식과 쪼개져 도착해도 안전한 파서, WebSocket 악수 키와 프레임, 첫 토큰까지의 시간
import importlib.util
import pathlib

import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_stream", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

TOKENS = ["The", " cat", " sat", ".", "\nNew line"]


def test_sse_puts_each_token_in_its_own_event_ending_with_a_blank_line():
    assert m.sse(["Hi", " there"]) == b"data: Hi\n\ndata:  there\n\n"


def test_sse_round_trips_tokens_including_a_newline_inside_a_token():
    assert list(m.parse_sse([m.sse(TOKENS)])) == TOKENS


def test_parser_gives_the_same_tokens_for_every_way_of_splitting_the_stream():
    data = m.sse(TOKENS)
    for i in range(len(data) + 1):
        assert list(m.parse_sse([data[:i], data[i:]])) == TOKENS


def test_parser_works_one_byte_at_a_time_and_holds_back_an_unfinished_event():
    data = m.sse(TOKENS)
    assert list(m.parse_sse(bytes([b]) for b in data)) == TOKENS
    assert list(m.parse_sse([data[:-1]])) == TOKENS[:-1]


def test_accept_key_matches_the_example_in_rfc_6455():
    assert m.accept_key("dGhlIHNhbXBsZSBub25jZQ==") == "s3pPLMBiTxaQ9kYGzzhZRbK+xOo="


def test_a_short_text_frame_is_two_header_bytes_plus_the_text():
    assert m.frame("Hi") == b"\x81\x02Hi"
    assert m.unframe(m.frame("hello")) == "hello"


def test_a_masked_client_frame_from_the_rfc_decodes_to_hello():
    masked = bytes([0x81, 0x85, 0x37, 0xFA, 0x21, 0x3D, 0x7F, 0x9F, 0x4D, 0x51, 0x58])
    assert m.unframe(masked) == "Hello"


def test_a_payload_over_125_bytes_is_refused_by_this_small_framer():
    with pytest.raises(ValueError):
        m.frame("x" * 126)


def test_streaming_shows_the_first_token_at_a_quarter_of_the_total_wait():
    first, total = m.timeline(20, 0.3, 0.05)
    assert (first, total) == (pytest.approx(0.35), pytest.approx(1.3))
    assert first / total == pytest.approx(0.27, abs=0.005)
