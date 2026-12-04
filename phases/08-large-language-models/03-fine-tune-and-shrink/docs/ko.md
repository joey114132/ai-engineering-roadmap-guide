# 미세 조정하고 줄이기 (Fine-Tune and Shrink)

> 큰 모델의 아주 작은 일부만 훈련해 새 것을 가르치고, 반올림으로 크기를 줄입니다.

**유형:** 만들기   **선수 지식:** 행렬, gradient descent   **시간:** 약 15분

![미세 조정하고 줄이기 (Fine-Tune and Shrink) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

얼려 둔 모델은 인쇄된 포스터와 같아요. LoRA는 포스터는 그대로 두고 그 위에 얇은 덧판을 훈련해요. 덧판은 작은 종이 두 장을 곱해서 만들고 바뀌는 내용을 전부 담아요.

quantization은 모든 가중치를 거친 눈금에 맞춰 반올림해서 모델이 더 적은 메모리에 들어가게 해요. 눈금 간격은 가장 큰 가중치로 정해지므로 이상치 하나가 있으면 작은 가중치도 모두 더 거칠게 반올림돼요.

## 핵심 용어

- **Open weights**: 훈련된 숫자를 내려받아 직접 돌릴 수 있는 모델입니다. 어떻게 쓸 수 있는지는 license가 정합니다.
- **Fine-tuning**: 미리 훈련된 모델을 내 예시로 더 훈련해서 스타일이나 작업을 배우게 하는 일입니다.
- **LoRA**: 모델을 얼려 두고 작은 행렬 두 개를 훈련해서 그 곱을 큰 행렬에 더하는 fine-tuning입니다.
- **Quantization**: 가중치마다 더 적은 비트로 저장하는 일입니다. 메모리는 아끼지만 반올림 오차가 생깁니다.

## 문제

수십억 개의 숫자를 가진 모델은 내 노트북의 메모리에 들어가지 않고 형식을 가르치려고 전부 바꾸는 것도 비용이 너무 큽니다. 아주 작은 일부만 훈련하고 결과를 망가뜨리지 않으면서 더 적은 메모리에 저장하려면 어떻게 해야 할까요?

## 개념

두 방법 모두 구조에 기댑니다. 쓸모 있는 변화는 rank가 작고 대부분의 가중치는 작습니다.

[![가중치를 점점 적은 비트로 반올림하며 계단이 거칠어지는 영상](../assets/clip.gif)](../assets/clip.mp4)

*같은 가중치를 8, 6, 5, 4, 3, 2비트로 반올림합니다. 계단은 거칠어지고 오차는 커집니다.*

![LoRA가 얼린 층 옆에 작은 훈련 경로를 더하는 모습](../assets/diagram-lora.png)

*얼린 층과 작은 경로가 같은 입력을 받고 결과를 더합니다.*

![이상치 하나가 텐서 전체의 거친 간격을 정하는 모습](../assets/diagram-outlier.png)

*전체에 간격 하나를 쓰면 블록마다 간격을 쓸 때보다 오차가 훨씬 큽니다.*

![rank별 LoRA 손실과 비트별 반올림 오차](../assets/fig-rank-and-outlier.png)

*rank 2는 rank 2 변화를 맞히고 블록이 이상치의 피해를 고칩니다.*

<details><summary>The math (optional)</summary>

LoRA는 `W`를 `W + B A`로 바꿉니다. `A`는 r 곱하기 d이고 `B`는 d 곱하기 r입니다. `d²` 대신 `2dr`개의 숫자만 훈련합니다. d = 4096 r = 8이면 16,777,216개 중 65,536개로 0.39%입니다. `B`는 0에서 시작하므로 훈련은 얼린 모델에서 출발합니다.

`b`비트에서는 0 양쪽으로 `2^(b-1) - 1`개의 눈금이 있습니다. 간격은 가장 큰 가중치를 그 수로 나눈 값입니다.
30짜리 이상치 하나가 있으면 8비트에서 간격이 0.236이라 평균 오차가 0.061이고 64개씩 블록으로 나누면 0.0085입니다.
가중치 70억 개 모델은 16비트에서 14GB 8비트에서 7GB 4비트에서 3.5GB입니다.

</details>

## 만들기

`lora_fit`은 `A`와 `B`만 훈련하고 `quantize`는 블록마다 자기 눈금에 맞춰 반올림합니다.

```python
A, B = rng.normal(0, 0.1, (r, d)), np.zeros((d, r))
for _ in range(steps):
    E = (W0 + B @ A) @ X - W1 @ X
    G = 2 * E @ X.T / E.size
    A, B = A - lr * B.T @ G, B - lr * G @ A.T

step = np.abs(chunk).max() / levels
out[i:i + size] = np.round(chunk / step) * step
```

rank 1은 rank 2 변화를 맞히지 못해서 손실이 더 내려가지 않습니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/08-large-language-models/03-fine-tune-and-shrink -q
python3 phases/08-large-language-models/03-fine-tune-and-shrink/code/main.py
```

## 실제 도구로 보기

PEFT는 실제 모델에 LoRA를 훈련하고 Transformers는 quantization된 가중치를 불러옵니다. open model을 돌리기 전에 model card에서 license와 크기를 읽으세요.

Sources: [LoRA paper](https://arxiv.org/abs/2106.09685), [PEFT docs](https://huggingface.co/docs/peft/index),
[Transformers quantization](https://huggingface.co/docs/transformers/main/en/quantization/overview),
[LLM.int8()](https://arxiv.org/abs/2208.07339).

## 결과물

`outputs/skill-lora-and-quantization-check.md`는 LoRA 훈련을 계획하고 quantization에 이상치가 있는지 확인해 줍니다.

## 연습 문제

1. 실제 변화를 rank 3으로 올리고 동작하는 가장 작은 LoRA rank를 찾으세요.
2. 이상치를 3.0으로 옮기고 텐서 전체 방식의 오차가 얼마나 나아지는지 보세요.
3. 가중치 130억 개 모델이 4비트에서 차지하는 메모리를 계산하세요.
