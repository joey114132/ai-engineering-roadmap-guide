# 모델을 REST 뒤에 두기 (A Model Behind REST)

> 모델을 작은 웹 API로 감싸고 실수마다 어떤 status code를 받는지 배웁니다.

**유형:** 만들기   **선수 지식:** 첫 모델을 API 뒤에 두기   **시간:** 약 15분

![모델을 REST 뒤에 두기 (A Model Behind REST) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

식당에는 메뉴와 웨이터와 주방이 있어요. 손님은 주방에 들어가지 않아요. 이름으로 주문하면 웨이터가 음식을 가져오거나 안 되는 이유를 말해 줘요.

웹 API는 모델의 웨이터예요. 요청은 무엇을 어떻게 원하는지 말해요. 답은 결과를 담고 있거나 무엇이 틀렸는지 알려 줘서 호출한 쪽이 고칠 수 있어요.

## 핵심 용어

- **Endpoint**: 주소와 method를 합친 것으로 핸들러 하나가 답하며 예를 들면 예측 만들기입니다.
- **Request**: 호출한 쪽이 보내는 메시지이고 method와 경로와 가끔 본문으로 이루어집니다.
- **Status code**: 답에 들어 있는 세 자리 숫자입니다. 요청이 성공했는지 누가 고쳐야 하는지를 알려 줍니다.
- **JSON**: 이름 붙은 값을 담는 평범한 텍스트이고 대부분의 요청과 답의 본문에 쓰입니다.
- **Validation**: 모델을 돌리기 전에 본문의 모양이 맞는지 확인하는 일입니다.

## 문제

노트북 안에 있는 모델은 폰 앱에 쓸모가 없습니다. 앱에는 변하지 않는 주소 하나와 문제가 있을 때 분명한 답이 필요합니다. 실수마다 답은 어떤 모양이어야 할까요?

## 개념

실제 AI 제품은 API를 거쳐 모델에 닿으므로 status code는 모든 client가 무엇이 틀렸는지 아는 방법입니다.

[![요청 아홉 개가 하나씩 들어와 status code를 받는 영상](../assets/clip.gif)](../assets/clip.mp4)

*요청마다 status code를 받습니다. 네 개는 성공했고 다섯 개는 호출한 쪽이 고쳐야 합니다.*

![요청 하나가 router와 handler를 지나는 흐름](../assets/diagram-request.png)

*router가 handler를 고르고 handler가 확인한 뒤 답합니다.*

![status code를 정하는 확인 순서](../assets/diagram-codes.png)

*경로를 먼저 보고 그다음 method를 보고 마지막에 본문을 봅니다.*

![시험 요청 아홉 개가 받은 status code](../assets/fig-status-counts.png)

*아홉 개 중 네 개가 성공했습니다.*

<details><summary>The math (optional)</summary>

장난감 모델은 (긍정 낱말 수 - 부정 낱말 수) / 낱말 수로 점수를 매깁니다. "fast and great"는 2 / 3 = 0.667이라 positive입니다. "slow and broken"은 -2 / 3이라 negative입니다.

status code는 첫 자리로 묶입니다. 2xx는 성공이고 4xx는 호출한 쪽이 요청을 바꿔야 한다는 뜻입니다.
시험 요청 아홉 개는 200이 둘 201이 둘 400이 하나 404가 둘 405가 하나 422가 하나입니다.

</details>

## 만들기

`handle`은 method와 경로와 본문을 받아 status와 답을 돌려주는 평범한 함수입니다. 시험에 network가 필요 없습니다.

```python
def handle(self, method, path, body=b""):
    parts = path.strip("/").split("/")
    if parts == ["predictions"]:
        return self._only(method, "POST", lambda: self._create(body))
    ...
    return 404, {"error": "no such path"}
```

JSON이 아닌 본문은 400을 받습니다. JSON이지만 모양이 틀리면 422를 받습니다. `make_server`는 같은 `Api`를 `http.server`로 실제 socket 뒤에 둡니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/14-ai-backend-and-api-development/01-a-model-behind-rest -q
python3 phases/14-ai-backend-and-api-development/01-a-model-behind-rest/code/main.py
```

## 실제 도구로 보기

FastAPI는 함수에 decorator를 붙여 endpoint를 선언하고 type hint로 본문을 확인합니다. Flask는 route decorator로 URL을 함수에 연결합니다. 둘 다 `handle`이 손으로 하는 routing과 parsing과 status code를 대신 해 줍니다.

Sources: [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/),
[Flask quickstart](https://flask.palletsprojects.com/en/stable/quickstart/),
[MDN HTTP methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods),
[MDN 422 status](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/422).

## 결과물

`outputs/skill-design-a-model-endpoint.md`는 코드를 쓰기 전에 endpoint와 본문과 status code를 적어 줍니다.

## 연습 문제

1. `DELETE /predictions/1`을 더하고 어떤 code를 돌려줄 수 있는지 정하세요.
2. `text`가 200자보다 길면 422를 돌려주게 만드세요.
3. `GET /predictions/`를 요청하고 `handle`이 무엇을 돌려주는지 말하세요.
