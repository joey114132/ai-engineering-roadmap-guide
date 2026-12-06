# API 뒤의 첫 모델 (A First Model Behind an API)

> 작은 모델을 학습해 저장하고 요청을 답하기 전에 검사하는 인터페이스로 감쌉니다.

**유형:** 만들기   **선수 지식:** 기울기와 경사 하강법, 한꺼번에 계산하는 배열   **시간:** 약 20분

![API 뒤의 첫 모델 (A First Model Behind an API) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

노트북 속 모델은 다른 사람이 질문할 수 있어야 쓸모가 있어요. 식당 계산대를 떠올려 보세요. 손님이 주문서를 내면 계산대가 주문서가 제대로 채워졌는지 보고 주방이 요리해서 음식이 나와요.

제대로 채우지 않은 주문서는 무엇이 잘못인지 적어서 바로 돌려줘요. 주방까지 가지 않아요.

## 핵심 용어

- **Request**: client가 모델에 무언가를 물으려고 보내는 메시지입니다.
- **Response**: 되돌려 보내는 메시지로 답이나 오류가 들어 있습니다.
- **API**: 프로그램이 서비스에 요청을 보내고 응답을 받는 약속된 방식입니다.
- **Validation**: 요청을 쓰기 전에 필드가 모두 있고 형식과 범위가 맞는지 확인하는 일입니다.
- **Status code**: 응답에 담겨 일이 어떻게 되었는지 알려 주는 숫자입니다. 성공은 200이고 입력 문제는 422입니다.

## 문제

스팸 모델을 학습했습니다. 메일 앱이 이메일의 링크 수와 느낌표 수를 보내고 판정을 돌려받으려 합니다. 앱이 필드를 빠뜨리거나 숫자 자리에 글자를 보내면 어떻게 될까요?

## 개념

실제로 쓰이는 모델은 대부분 인터페이스 뒤에 있으므로 잘못된 입력을 안전하게 다루는 일이 모델만큼 중요합니다.

[![검사를 지나는 요청 셋 중 둘은 답을 받고 하나는 막히는 영상](../assets/clip.gif)](../assets/clip.mp4)

*요청 1과 2는 모델에 닿아 200을 받고 요청 3은 필드가 빠져 422를 받습니다.*

![요청 하나가 거치는 길](../assets/diagram-request-path.gif)

*잘못된 입력은 검사에서 바로 답하고 모델에는 닿지 않습니다.*

![한 번 학습하고 여러 번 쓰는 흐름](../assets/diagram-train-once.gif)

*학습이 끝나면 weights를 저장하고 서버가 한 번 불러옵니다.*

![학습 loss와 서비스하는 확률 곡선](../assets/fig-train-and-serve.gif)

*학습으로 loss가 0.69에서 0.01로 내려갑니다. 링크가 많을수록 서비스하는 확률이 오릅니다.*

<details><summary>The math (optional)</summary>

모델은 p = σ(w·x + b)를 계산하고 σ(z) = 1 / (1 + e⁻ᶻ)입니다. loss는 −[y ln p + (1 − y) ln(1 − p)]의 평균입니다.

weights가 0이면 모든 p가 0.5라서 처음 loss는 ln 2 = 0.693입니다. w에 대한 기울기는 (p − y)·x의 평균이고 테스트가 이를 수치로 잰 기울기와 비교합니다.

</details>

## 만들기

`train`은 경사 하강법을 돌리고 `save`와 `load`는 JSON을 쓰며 `handle`은 웹 프레임워크 없이 API 전체를 함수 하나에 담습니다.

```python
def handle(model, body):
    try:
        x = parse(body)
    except ValueError as e:
        return 422, {"error": str(e)}
    p = predict(model, x)
    return 200, {"spam_probability": round(p, 4), "label": "spam" if p >= 0.5 else "ok"}
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/03-python-for-ai/03-a-first-model-behind-an-api -q
python3 phases/03-python-for-ai/03-a-first-model-behind-an-api/code/main.py
```

## 실제 도구로 보기

FastAPI에서는 route가 `handle`을 부르고 그 상태 코드를 돌려줍니다. 코드로만 보여 주며 FastAPI가 없으면 그 테스트는 건너뜁니다.

```python
@app.post("/predict")
def route(body: dict):
    status, out = handle(MODEL, body)
    return JSONResponse(out, status_code=status)
```

Sources: [FastAPI first steps](https://fastapi.tiangolo.com/tutorial/first-steps/),
[FastAPI testing](https://fastapi.tiangolo.com/tutorial/testing/).

## 결과물

`outputs/skill-model-api-checklist.md`는 모델 endpoint의 입력 검사와 분명한 오류와 안전한 불러오기를 점검합니다.

## 연습 문제

1. `{"links": 2, "exclaims": 2}`를 `handle`에 보내고 0.5의 어느 쪽에 놓이는지 말하세요.
2. 필드마다 상한 100을 더하고 테스트를 먼저 쓰세요.
3. `steps=50`으로 학습해서 링크 5개와 느낌표 1개의 응답을 전체 학습한 모델과 비교하세요.
