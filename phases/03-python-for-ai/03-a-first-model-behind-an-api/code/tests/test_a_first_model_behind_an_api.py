# 레슨 03/03 테스트: 로지스틱 모델 학습, 저장과 불러오기, 요청 검증과 상태 코드, 선택적으로 FastAPI 감싸기
import importlib.util
import json
import pathlib

import numpy as np
import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_api", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

MODEL = m.train(m.X, m.Y)


def test_the_gradient_matches_a_numerical_slope():
    w, b = np.array([0.3, -0.2]), 0.1
    gw, gb = m.grad(w, b, m.X, m.Y)
    h = 1e-6
    for i in range(2):
        d = np.zeros(2)
        d[i] = h
        assert gw[i] == pytest.approx((m.loss(w + d, b, m.X, m.Y) - m.loss(w - d, b, m.X, m.Y)) / (2 * h), abs=1e-6)
    assert gb == pytest.approx((m.loss(w, b + h, m.X, m.Y) - m.loss(w, b - h, m.X, m.Y)) / (2 * h), abs=1e-6)


def test_training_lowers_the_loss_and_separates_the_toy_data():
    start = m.loss(np.zeros(2), 0.0, m.X, m.Y)
    end = m.loss(np.array(MODEL["w"]), MODEL["b"], m.X, m.Y)
    assert start == pytest.approx(np.log(2)) and end < 0.15
    assert all((m.predict(MODEL, x) >= 0.5) == bool(y) for x, y in zip(m.X, m.Y))


def test_more_links_means_a_higher_spam_probability_and_always_between_0_and_1():
    ps = [m.predict(MODEL, [k, 1]) for k in range(0, 9)]
    assert all(0 < p < 1 for p in ps) and ps == sorted(ps)


def test_a_saved_model_loads_back_and_predicts_the_same_number():
    again = m.load(m.save(MODEL))
    assert again == MODEL and m.predict(again, [5, 1]) == m.predict(MODEL, [5, 1])
    assert set(json.loads(m.save(MODEL))) == {"w", "b"}


def test_a_good_request_gets_200_with_the_models_probability_and_a_label():
    status, out = m.handle(MODEL, {"links": 5, "exclaims": 1})
    assert status == 200 and out["spam_probability"] == pytest.approx(m.predict(MODEL, [5, 1]), abs=1e-4)
    assert out["label"] == ("spam" if out["spam_probability"] >= 0.5 else "ok")


@pytest.mark.parametrize("body, text", [
    ({"links": 5}, "missing field: exclaims"),
    ({"links": "five", "exclaims": 1}, "links must be a number"),
    ({"links": 5, "exclaims": -1}, "exclaims must be zero or more"),
    ({"links": True, "exclaims": 1}, "links must be a number"),
    ({"links": float("nan"), "exclaims": 1}, "links must be zero or more"),
    ([1, 2], "body must be a JSON object"),
    (None, "body must be a JSON object"),
])
def test_a_bad_request_gets_422_and_a_message_naming_the_problem(body, text):
    status, out = m.handle(MODEL, body)
    assert status == 422 and out == {"error": text}


def test_the_two_example_requests_of_the_lesson_give_these_exact_replies():
    assert m.handle(MODEL, {"links": 5, "exclaims": 1}) == (200, {"spam_probability": 0.9863, "label": "spam"})
    assert m.handle(MODEL, {"links": 0, "exclaims": 0}) == (200, {"spam_probability": 0.0022, "label": "ok"})


def test_unknown_extra_fields_are_ignored_not_an_error():
    assert m.handle(MODEL, {"links": 1, "exclaims": 1, "note": "hi"})[0] == 200


def test_fastapi_wrapper_gives_the_same_answers_when_fastapi_is_installed():
    fastapi = pytest.importorskip("fastapi")
    pytest.importorskip("httpx")
    from fastapi.responses import JSONResponse
    from fastapi.testclient import TestClient

    app = fastapi.FastAPI()

    @app.post("/predict")
    def route(body: dict):
        status, out = m.handle(MODEL, body)
        return JSONResponse(out, status_code=status)

    c = TestClient(app)
    assert c.post("/predict", json={"links": 5, "exclaims": 1}).json() == m.handle(MODEL, {"links": 5, "exclaims": 1})[1]
    assert c.post("/predict", json={"links": 5}).status_code == 422
