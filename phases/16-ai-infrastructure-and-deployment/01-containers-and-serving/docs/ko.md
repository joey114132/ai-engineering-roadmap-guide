# 컨테이너와 서빙 (Containers and Serving)

> 응답이 빠른 모델도 부하에서는 뒤처지는 이유와 batching과 replica가 그것을 해결하는 방법을 봅니다.

**유형:** 만들기   **선수 지식:** API 뒤에 있는 모델과 Python 기초   **시간:** 약 15분

![컨테이너와 서빙 (Containers and Serving) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

바리스타는 한 번 만들 때마다 원두를 갈고 기계를 닦아야 해요. 몇 잔을 만들든 이 준비는 똑같아요. 한 잔씩 만들면 손님이 그 준비보다 빨리 올 때마다 줄이 길어져요.

몇 초 기다렸다가 여러 잔을 한꺼번에 만들면 준비를 같이 쓰니 줄이 짧게 유지돼요. 바리스타를 한 명 더 두면 나란히 일해서 줄을 줄여요. 모델 서버에도 똑같은 두 가지 방법이 있어요.

## 핵심 용어

- **Container**: 필요한 것을 모두 담아 포장한 프로그램으로 기계 안의 다른 프로그램과 분리되어 돌아갑니다.
- **Replica**: 같은 container image로 시작한 서비스의 실행 중인 복사본 하나입니다.
- **Batching**: 요청 여러 개를 모델 호출 한 번으로 처리하는 것입니다.
- **Latency**: 요청을 보내고 답을 받을 때까지 걸리는 시간입니다.
- **Readiness check**: 모델을 다 불러오기 전에는 복사본에 트래픽을 보내지 않게 하는 검사입니다.

## 문제

모델은 요청 하나에 25 ms가 걸려서 초당 40개를 처리할 거라 기대합니다. 초당 60개가 오면 뒤에 선 줄이 끝없이 길어집니다. 모델은 느려지지 않았는데 사용자는 답을 몇 초씩 기다립니다.

## 개념

서빙은 줄 서기이고 batching이나 replica를 늘리면 줄이 길어지지 않습니다.

[![한 건씩 처리의 지연만 오르고 batching과 replica 둘은 낮게 머무는 영상](../assets/clip.gif)](../assets/clip.mp4)

*같은 요청이 서버 세 개에 도착합니다. 한 건씩 처리만 올라가서 끝에는 4776 ms가 됩니다.*

![image가 container가 되고 ready 검사를 통과한 뒤 트래픽을 받는 흐름](../assets/diagram-image-to-traffic.png)

*복사본은 모델을 다 불러온 뒤에야 요청을 받습니다.*

![요청이 한 batch로 묶여 모델 호출 하나를 같이 쓰는 그림](../assets/diagram-batching.png)

*batch는 가득 차거나 10 ms가 지나면 닫힙니다.*

![세 설정의 시간별 지연과 batch 크기별 처리 요청 수](../assets/fig-latency-and-throughput.png)

*호출당 요청 2개만 돼도 초당 도착하는 60개보다 많이 처리합니다.*

<details><summary>The math (optional)</summary>

요청 `n`개를 담은 호출은 `20 + 5n` ms가 들어서 한 번에 하나씩 처리하면 초당 `1000 / 25 = 40`개를 처리합니다. 도착하는 60개보다 적습니다.

호출당 2개면 초당 66.7개를 처리하고 8개면 133개를 처리합니다. 한 건씩 처리하는 replica 둘은 80개를 처리합니다. 95번째 백분위 지연은 한 건씩 4486 ms, batching 72 ms, replica 둘 78 ms입니다.

</details>

## 만들기

서버는 가장 오래 기다린 요청을 잡은 뒤 batch가 가득 차거나 `max_wait` ms가 지날 때까지 기다립니다. batch의 모든 요청이 함께 끝납니다.

```python
full = a[i + max_batch - 1] if i + max_batch <= len(a) else math.inf
close = max(t0, min(full, a[i] + max_wait))
j = i
while j < len(a) and j - i < max_batch and a[j] <= close:
    j += 1
done = close + cost(j - i)
```

아직 불러오는 중인 replica는 놀고 있는 것이 아니라서 일은 다른 replica로 갑니다.

```python
free = list(ready_at) if ready_at else [0.0] * replicas
r = min(range(len(free)), key=free.__getitem__)
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/16-ai-infrastructure-and-deployment/01-containers-and-serving -q
python3 phases/16-ai-infrastructure-and-deployment/01-containers-and-serving/code/main.py
```

## 실제 도구로 보기

Docker가 image를 만들고 Kubernetes가 replica를 계속 띄워 두면서 readiness probe가 통과할 때까지 트래픽을 막습니다. Triton의 dynamic batcher는 `max_batch`처럼 요청을 묶습니다. 그 설정을 `max_batch`와 `replicas`와 `ready_at`에 견줘 보세요.

Sources: [Docker get started](https://docs.docker.com/get-started/),
[Kubernetes probes](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/),
[Triton model configuration](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/model_configuration.html).

## 결과물

`outputs/skill-serving-check.md`는 모델 서비스의 batching과 replica 수와 readiness 설정을 점검합니다.

## 연습 문제

1. `max_batch=8`에서 `max_wait`를 0으로 바꾸고 평균 batch 크기가 어떻게 변하는지 말하세요.
2. 도착 속도를 초당 100개로 올리고 어느 설정이 여전히 따라가는지 찾으세요.
3. replica 하나에 `ready_at=[3000.0]`을 주고 첫 요청의 지연을 읽으세요.
