# 레슨 14/01 테스트: 모델 하나를 REST 자원으로 감쌌을 때 경로와 메서드와 본문마다 정해진 상태 코드가 나온다
import collections
import importlib.util
import json
import pathlib
import threading
import urllib.request
from urllib.error import HTTPError

import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_rest", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def post(api, text):
    return api.handle("POST", "/predictions", json.dumps({"text": text}).encode())


def test_the_toy_model_scores_words_and_labels_them():
    assert m.predict("fast and great") == {"label": "positive", "score": 0.667}
    assert m.predict("slow and broken")["label"] == "negative"
    assert m.predict("the table")["label"] == "neutral"


def test_health_answers_200():
    assert m.Api().handle("GET", "/health") == (200, {"status": "ok"})


def test_post_creates_a_resource_and_get_reads_the_same_one_back():
    api = m.Api()
    status, made = post(api, "fast and great")
    assert status == 201 and made["location"] == "/predictions/1"
    assert api.handle("GET", made["location"]) == (200, {"id": "1", "label": "positive", "score": 0.667})


def test_get_changes_nothing_but_post_adds_an_item_each_time():
    api = m.Api()
    post(api, "good"), post(api, "good")
    assert len(api.items) == 2
    api.handle("GET", "/predictions/1"), api.handle("GET", "/predictions/1")
    assert len(api.items) == 2


def test_a_body_that_is_not_json_is_400_and_a_wrong_shape_is_422():
    api = m.Api()
    assert api.handle("POST", "/predictions", b"not json")[0] == 400
    for body in (b"{}", b'{"text": 5}', b'{"text": "  "}', b"[1]"):
        assert api.handle("POST", "/predictions", body)[0] == 422
    assert api.items == {}


def test_unknown_id_and_unknown_path_are_404():
    api = m.Api()
    assert api.handle("GET", "/predictions/9")[0] == 404
    assert api.handle("GET", "/models")[0] == 404


def test_a_known_path_with_the_wrong_method_is_405_and_names_the_allowed_one():
    status, body = m.Api().handle("DELETE", "/health")
    assert status == 405 and body["allow"] == "GET"


def test_the_demo_requests_end_in_the_lesson_status_counts():
    api = m.Api()
    codes = collections.Counter(api.handle(*r)[0] for r in m.DEMO)
    assert codes == {200: 2, 201: 2, 400: 1, 404: 2, 405: 1, 422: 1}


def test_a_real_server_returns_the_same_status_over_http():
    srv = m.make_server(0)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_port}"
    try:
        with urllib.request.urlopen(base + "/health") as r:
            assert r.status == 200 and json.load(r) == {"status": "ok"}
        with pytest.raises(HTTPError) as e:
            urllib.request.urlopen(base + "/nothing")
        assert e.value.code == 404
    finally:
        srv.shutdown()
