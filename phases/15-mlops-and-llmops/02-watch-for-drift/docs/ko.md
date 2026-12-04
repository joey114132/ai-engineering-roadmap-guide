# 드리프트 감시 (Watch for Drift)

> 실시간 입력을 학습 입력과 비교해서 답이 조용히 나빠지기 전에 경보를 냅니다.

**유형:** 만들기   **선수 지식:** 확률 기초와 API 뒤에 있는 모델   **시간:** 약 15분

![드리프트 감시 (Watch for Drift) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

요리사가 여름 토마토로 수프 맛을 맞췄어요. 겨울에는 토마토 맛이 달라지는데 요리사는 같은 레시피를 쓰니 그릇마다 맛이 어긋나요.

monitoring은 배달된 상자의 맛을 보고 여름 토마토와 비교하는 일이에요. 모델도 약점이 같아요. 입력이 학습 데이터에서 멀어지면 답이 어긋나는데 진짜 정답은 너무 늦게 와서 미리 알려 주지 못해요.

## 핵심 용어

- **Drift**: 모델이 받는 입력이 학습할 때 본 입력과 달라지는 변화입니다.
- **Reference data**: 실시간 요청을 비교할 기준이 되는 학습 시점의 표본입니다.
- **PSI**: 분포 하나가 다른 분포에서 얼마나 움직였는지 나타내는 점수입니다. 0이면 같고 클수록 멀리 떨어진 것입니다.
- **Alert threshold**: 이 점수를 넘으면 monitor가 경보를 울리는 기준선입니다.
- **Span**: "predict"처럼 요청의 한 단계를 재서 걸린 시간과 함께 남긴 기록입니다.

## 문제

모델은 하루 종일 요청을 받지만 아무도 모델이 받는 숫자를 확인하지 않습니다. 어느 주에 새 앱 버전이 두 배 큰 값을 보내기 시작합니다. 서비스는 멀쩡히 떠서 답을 내므로 오류가 한 번도 나지 않습니다.

## 개념

monitor는 "입력이 움직였다"를 요청 창마다 숫자 하나로 바꿉니다.

[![실시간 히스토그램이 학습 히스토그램의 오른쪽으로 밀리고 PSI 막대가 선을 넘는 영상](../assets/clip.gif)](../assets/clip.mp4)

*실시간 창이 학습 분포의 오른쪽으로 밀립니다. PSI 막대는 창 6부터 점선을 넘어 올라갑니다.*

![학습 데이터와 실시간 창이 PSI로 가고 경보로 이어지는 흐름](../assets/diagram-drift-flow.png)

*창마다 같은 기준과 비교합니다.*

![요청이 빠른 입력 점검과 느린 정확도 점검으로 갈라지는 그림](../assets/diagram-input-first.png)

*입력은 바로 알 수 있고 정답은 나중에 옵니다.*

![창별 PSI 막대와 학습 대비 실시간 히스토그램](../assets/fig-psi-by-window.png)

*조용한 창은 0.04 아래에 머뭅니다. 변화는 창 5에서 시작해서 창 6부터 경보가 울립니다.*

<details><summary>The math (optional)</summary>

reference를 decile 기준으로 10개 bin에 나눕니다. bin마다 reference 비율을 `p`, 실시간 비율을 `q`라 하면 `PSI = sum((q - p) * ln(q / p))`입니다. 항마다 음수가 아니므로 PSI도 음수가 아닙니다.

창 5는 평균이 0.3 움직였고 PSI는 0.12입니다. 창 6은 0.6 움직였고 PSI가 0.47이라 문턱 0.2를 넘습니다.

</details>

## 만들기

PSI는 두 표본을 reference의 decile로 나눠 셉니다. 경계 밖의 값은 바깥 bin에 들어가고 하한값이 빈 bin 때문에 log가 깨지는 것을 막습니다.

```python
def shares(xs):
    counts = [0] * bins
    for x in xs:
        counts[bisect.bisect(cuts, x)] += 1
    return [max(c / len(xs), 1e-4) for c in counts]

return sum((q - p) * math.log(q / p) for p, q in zip(shares(ref), shares(live)))
```

span은 한 단계의 시간을 재서 그 단계가 실패해도 기록합니다.

```python
@contextmanager
def span(log, name):
    t = time.perf_counter()
    try:
        yield
    finally:
        log.append({"span": name, "ms": (time.perf_counter() - t) * 1000})
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/15-mlops-and-llmops/02-watch-for-drift -q
python3 phases/15-mlops-and-llmops/02-watch-for-drift/code/main.py
```

## 실제 도구로 보기

Evidently는 reference 표와 실시간 표로 drift 보고서를 만들고 OpenTelemetry는 운영 중에 span을 기록합니다. 두 도구의 drift 점수와 span 이름을 `psi` 및 `span`과 비교해 보세요.

Sources: [Evidently docs](https://docs.evidentlyai.com/), [OpenTelemetry docs](https://opentelemetry.io/docs/).

## 결과물

`outputs/skill-drift-watch-check.md`는 서비스에 빠진 입력 monitor와 alert threshold와 요청 시간 기록을 점검합니다.

## 연습 문제

1. `make_stream`의 이동폭을 `step=0.15`로 바꾸고 처음 경보가 울리는 창을 찾으세요.
2. 평균은 0으로 두고 실시간 퍼짐만 2로 바꿔서 PSI를 읽으세요.
3. `psi`를 `span`으로 감싸서 창 하나에 걸리는 시간을 출력하세요.
