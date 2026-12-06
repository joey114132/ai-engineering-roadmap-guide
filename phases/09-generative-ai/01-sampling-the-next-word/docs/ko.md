# 다음 낱말 뽑기 (Sampling the Next Word)

> 다음 낱말의 확률을 글로 바꾸는 법과 탐욕이 반복하는 이유, 필터가 샘플링을 지켜 주는 방법을 봅니다.

**유형:** 만들기   **선수 지식:** 확률, softmax   **시간:** 약 15분

![다음 낱말 뽑기 (Sampling the Next Word) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

모델은 다음에 올 낱말마다 확률을 주고 어떻게 하나를 고를지는 우리가 정해요. 언제나 가장 높은 낱말만 고르는 건 매일 좋아하는 음식만 시키는 것과 같아요. 놀랄 일이 없고 곧 같은 말을 되풀이해요.

우연에 맡기면 변화가 생기지만 드문 낱말이 가끔 뽑혀요. 그래서 먼저 가능성이 낮은 낱말을 메뉴에서 지워요. top-k는 정해진 개수만 남기고 top-p는 확률의 대부분을 덮을 만큼만 남겨요.

## 핵심 용어

- **Greedy decoding**: 다음 token 중 가장 그럴듯한 하나를 언제나 고르는 방법입니다. 빠르지만 되풀이하기 쉽습니다.
- **Temperature**: 높이면 확률이 평평해지고 낮추면 뾰족해지는 조절 다이얼입니다.
- **Top-k**: 가장 그럴듯한 token k개만 남기고 그 안에서 뽑습니다.
- **Top-p**: 확률의 합이 p가 될 때까지 가장 그럴듯한 token을 가장 적게 남기고 그 안에서 뽑습니다.

## 문제

탐욕 모델은 "the" 다음에 "the cat the cat the cat"을 내놓습니다. 일반 샘플링은 반복을 피하지만 가끔 말이 안 되는 낱말을 고릅니다. 말이 안 되지 않으면서 변화를 지키려면 어떻게 해야 할까요?

## 개념

디코딩은 확률과 뽑기 사이의 필터이고 어디서 자르느냐가 반복과 엉뚱함을 가릅니다.

[![p가 커질수록 확률 막대가 꼬리부터 회색으로 바뀌는 영상](../assets/clip.gif)](../assets/clip.mp4)

*p가 오르면 가장 큰 것부터 막대가 남고 주황색 누적선이 자르는 위치를 보여 줍니다.*

![점수, temperature, softmax, 자르기, 뽑기](../assets/diagram-pipeline.gif)

*탐욕은 뽑기를 건너뛰고 샘플링은 꼬리를 먼저 자릅니다.*

![탐욕은 한 쌍을 되풀이하고 샘플링은 변화가 있다](../assets/diagram-greedy-vs-sampling.gif)

*같은 확률이 탐욕에서는 반복이 되고 샘플링에서는 변화가 됩니다.*

![top-p가 남기는 낱말 수와 방법별 반복 비율](../assets/fig-cutoff-and-repeats.gif)

*모델이 확신하면 top-p는 적게 남기고 탐욕은 가장 많이 되풀이합니다.*

<details><summary>The math (optional)</summary>

점수 여덟 개는 확률 0.405, 0.246, 0.149, 0.090, 0.067, 0.033, 0.007, 0.003을 줍니다. 위 다섯 개의 누적합은 0.405, 0.651, 0.800, 0.890, 0.957입니다.

p = 0.9인 top-p는 다섯 개에서 멈춥니다. 네 개는 0.890에 그치기 때문입니다. 남긴 확률은 합이 다시 1이 되도록 0.957로 나눕니다. k = 3인 top-k는 언제나 세 개를 남깁니다.

</details>

## 만들기

`top_p`는 가장 그럴듯한 낱말부터 내려가며 누적합이 `q`에 닿을 때까지 남기고 살아남은 것을 다시 정규화합니다.

```python
def top_p(p, q):
    keep, total = set(), 0.0
    for i in sorted(range(len(p)), key=lambda i: -p[i]):
        keep.add(i)
        total += p[i]
        if total >= q:
            break
    return renorm([x if i in keep else 0.0 for i, x in enumerate(p)])
```

`generate`는 temperature와 필터를 적용한 다음 가장 높은 낱말을 고르거나 무작위로 뽑습니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/09-generative-ai/01-sampling-the-next-word -q
python3 phases/09-generative-ai/01-sampling-the-next-word/code/main.py
```

## 실제 도구로 보기

Transformers의 `generate`는 같은 다이얼을 `do_sample`, `temperature`, `top_k`, `top_p`로 제공합니다. 거기에 내 값을 넣어 보고 레슨과 비교하세요.

Sources: [text generation strategies](https://huggingface.co/docs/transformers/generation_strategies),
[Neural Text Degeneration](https://arxiv.org/abs/1904.09751).

## 결과물

`outputs/skill-sampling-settings.md`는 작업에 맞는 디코딩 설정을 고르고 그 득실을 설명해 줍니다.

## 연습 문제

1. top-p가 정확히 네 개를 남기는 p를 찾으세요.
2. `generate`를 `k=2`와 `p=0.5`로 함께 돌리고 결과를 설명하세요.
3. `LOGITS`에 낱말 하나를 더하고 top-p가 몇 개를 남기는지 보세요.
