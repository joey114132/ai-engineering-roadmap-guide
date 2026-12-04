# GPU와 여러 기계 (GPUs and Many Machines)

> 학습 batch 하나를 여러 worker에 나누고 답이 달라지지 않는 것을 확인한 뒤 worker를 늘려도 이득이 줄어드는 이유를 봅니다.

**유형:** 만들기   **선수 지식:** gradient descent와 GPU라는 개념   **시간:** 약 20분

![GPU와 여러 기계 (GPUs and Many Machines) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

친구들과 산더미 같은 우편물을 분류한다고 해 봐요. 더미를 나눠 주고 각자 자기 몫을 센 다음 모두가 합계를 맞춰 보면 돼요.

더미를 나누면 세는 일이 빨라져요. 합계를 맞추는 시간은 친구가 늘어도 줄지 않아요. 그래서 친구가 한 명 늘 때마다 도움은 조금씩 작아져요.

## 핵심 용어

- **Shard**: GPU 하나가 맡는 batch의 한 조각입니다.
- **Data parallelism**: 모든 GPU가 모델 전체를 갖고 각자의 shard로 학습하는 방식입니다.
- **All-reduce**: 모든 GPU가 모든 gradient의 평균을 갖게 되는 단계입니다.
- **Speedup**: 한 단계가 GPU 하나일 때보다 몇 배 빠른지를 나타냅니다.

## 문제

GPU 하나로 한 단계에 128 ms가 걸립니다. GPU를 늘리면 16배 빨라질 거라 기대합니다. 그런데 GPU끼리 말을 주고받는 시간이 단계마다 커져서 16개로도 2.8배만 빨라집니다.

## 개념

data parallelism은 무엇을 배우는지는 그대로 두고 속도만 바꿉니다.

[![worker 하나와 넷의 직선이 학습 내내 겹치는 영상](../assets/clip.gif)](../assets/clip.mp4)

*색 하나가 worker 하나의 shard입니다. worker 하나와 넷이 같은 직선을 배웁니다.*

![batch를 나눠 주고 gradient를 평균 내서 모든 GPU가 같은 걸음을 내딛는 그림](../assets/diagram-parallel-step.png)

*모든 GPU가 단계마다 같은 weight로 끝납니다.*

![GPU가 늘면 계산 시간은 줄고 통신 시간은 그대로인 그림](../assets/diagram-compute-vs-comms.png)

*통신은 줄지 않는 부분입니다.*

![단계 시간의 계산과 통신 몫, GPU 수에 따른 speedup](../assets/fig-speedup.png)

*GPU가 8개를 넘으면 단계의 대부분이 통신입니다.*

<details><summary>The math (optional)</summary>

단계당 계산은 GPU `k`개일 때 `256 × 0.5 / k` ms입니다. ring 방식 all-reduce는 `2(k−1)/k × 20` ms가 드는데 NCCL 문서도 같은 꼴을 씁니다.

`k = 16`이면 `8 + 37.5 = 45.5` ms이고 한 개일 때 128 ms와 견주면 speedup이 2.81입니다. 상한은 `128 / 40 = 3.2`라서 GPU를 얼마를 더해도 넘지 못합니다.

</details>

## 만들기

worker마다 자기 shard의 gradient를 구합니다. 평균은 shard 크기로 가중해야 합니다. 그렇지 않으면 크기가 다른 shard에서 batch 하나로 계산한 답과 달라집니다.

```python
def allreduce(grads, sizes):
    total = sum(sizes)
    return [sum(g[i] * n for g, n in zip(grads, sizes)) / total for i in range(2)]
```

테스트는 이 가중 평균이 전체 batch의 gradient와 정확히 같은지 확인합니다. worker 하나와 넷이 단계마다 같은 loss를 내는지도 확인합니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/16-ai-infrastructure-and-deployment/02-gpus-and-many-machines -q
python3 phases/16-ai-infrastructure-and-deployment/02-gpus-and-many-machines/code/main.py
```

## 실제 도구로 보기

PyTorch의 DistributedDataParallel이 이 반복을 실제 GPU에서 돌립니다. Ray는 Python 함수를 task로 만들어 여러 기계에서 실행하고 Kubernetes는 GPU를 배정합니다. 그 설정을 `shard`와 `allreduce`와 `step_time`에 견줘 보세요.

Sources: [PyTorch DDP tutorial](https://pytorch.org/tutorials/beginner/ddp_series_intro.html),
[NCCL performance notes](https://github.com/NVIDIA/nccl-tests/blob/master/doc/PERFORMANCE.md),
[Ray Core walkthrough](https://docs.ray.io/en/latest/ray-core/walkthrough.html).

## 결과물

`outputs/skill-scaling-check.md`는 여러 GPU 계획의 예상 speedup과 통신 비중을 점검합니다.

## 연습 문제

1. `RING_MS`를 5로 바꾸고 효율이 50퍼센트를 넘는 GPU 수가 몇 개까지인지 찾으세요.
2. `allreduce`의 가중 평균을 단순 평균으로 바꾸고 어느 테스트가 실패하는지 읽으세요.
3. `BATCH`를 1024로 올리고 speedup이 좋아지는 이유를 설명하세요.
