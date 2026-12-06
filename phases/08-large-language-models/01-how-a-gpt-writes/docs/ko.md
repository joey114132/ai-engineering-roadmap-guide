# GPT는 어떻게 글을 쓸까 (How a GPT Writes)

> 언어 모델이 다음 단어마다 점수를 매기고 하나를 뽑는 일을 반복하며 글을 쓰는 모습을 봅니다.

**유형:** 만들기   **선수 지식:** 파이썬 기초, 확률   **시간:** 약 15분

![GPT는 어떻게 글을 쓸까 (How a GPT Writes) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

언어 모델은 주머니에서 낱말 카드를 뽑는 것처럼 글을 써요. 다음에 올 가능성이 큰 낱말일수록 주머니에 카드가 많이 들어 있어요. 하나를 뽑아 적고 다시 뽑아요.

temperature는 주머니를 바꿔요. 낮추면 드문 카드가 빠져서 같은 낱말이 계속 나와요. 높이면 드문 카드가 늘어나서 엉뚱한 낱말이 나오고 글이 흘러가 버려요.

## 핵심 용어

- **Token**: 모델이 읽고 쓰는 글 조각입니다. 보통 낱말 하나나 낱말의 일부입니다.
- **Logit**: 모델이 다음에 올 수 있는 token마다 매기는 원점수입니다. 높을수록 더 그럴듯합니다.
- **Temperature**: 높이면 다음 token의 확률이 평평해지고 낮추면 뾰족해지는 조절 다이얼입니다.
- **Parameter**: 모델 안에 학습으로 얻은 숫자 하나입니다. 개수를 세면 모델이 차지하는 메모리를 알 수 있습니다.

## 문제

채팅 어시스턴트는 한 번에 낱말 하나씩 답하고 같은 질문에도 답이 달라질 수 있습니다. 왜 어떤 때는 같은 말을 되풀이하고 어떤 때는 횡설수설할까요? 이 일을 하는 모델은 얼마나 클까요?

## 개념

GPT의 모든 답은 반복 고리 하나라서 이 고리가 되풀이와 횡설수설과 크기를 설명해 줍니다.

[![확률 막대가 그려지며 낱말이 하나씩 나타나는 영상](../assets/clip.gif)](../assets/clip.mp4)

*문장이 낱말 하나씩 자랍니다. 각 낱말은 그 단계의 막대에서 뽑힙니다.*

![점수, 확률, 뽑기, 덧붙이기로 이어지는 반복 고리](../assets/diagram-write-loop.gif)

*새 token마다 같은 다섯 단계가 반복됩니다.*

![GPT-2 small의 부분별 parameter 수](../assets/diagram-where-params.gif)

*숫자가 가장 많은 곳은 MLP이고 가장 큰 단일 표는 token table입니다.*

![세 가지 temperature에서의 다음 낱말 확률](../assets/fig-temperature.gif)

*temperature가 낮으면 확률이 가장 그럴듯한 낱말에 쏠립니다.*

<details><summary>The math (optional)</summary>

temperature `T`를 쓴 softmax는 점수 `z`를 `p_i = exp(z_i / T) / sum_j exp(z_j / T)`로 바꿉니다. "the" 다음에 cat과 dog는 두 번 mat과 log는 한 번 나오므로 점수는 ln 2와 0입니다.
`T = 1`이면 1/3, 1/3, 1/6, 1/6이 됩니다. `T = 0.5`이면 가중치가 4, 4, 1, 1이라 0.4, 0.4, 0.1, 0.1입니다.

GPT-2 small은 너비 768인 block 12개와 낱말 50,257개의 어휘를 가집니다.
token table은 50,257 × 768 = 38,597,376입니다.
block 하나에 attention이 2,362,368개 MLP가 4,722,432개 있습니다. 전체는 124,439,808입니다.

</details>

## 만들기

token은 가장 긴 조각부터 맞추는 방식으로 나누고 각 단계는 횟수를 확률로 바꿉니다.

```python
def softmax(logits, T=1.0):
    top = max(logits)
    e = [math.exp((z - top) / T) for z in logits]
    return [x / sum(e) for x in e]

def generate(start, n, T=1.0, seed=0):
    rng, words, steps = random.Random(seed), [start], []
    for _ in range(n):
        p = softmax(next_logits(words[-1]), T)
        words.append(rng.choices(VOCAB, p)[0])
        steps.append(p)
    return words, steps
```

`gpt_parts()`는 부분별 weight와 bias의 개수를 더합니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/08-large-language-models/01-how-a-gpt-writes -q
python3 phases/08-large-language-models/01-how-a-gpt-writes/code/main.py
```

## 실제 도구로 보기

`tokenize`를 `tiktoken`과 비교하고 `gpt_params()`를 GPT-2 모델의 `sum(p.numel() for p in model.parameters())`와 비교해 보세요. 라이브러리마다 셈이 다를 수 있습니다.

Sources: [GPT-2 in Transformers](https://huggingface.co/docs/transformers/model_doc/gpt2), [tiktoken](https://github.com/openai/tiktoken).

## 결과물

`outputs/skill-token-and-size-check.md`는 모델을 고르기 전에 token 수와 parameter 수를 어림해 줍니다.

## 연습 문제

1. `generate`를 temperature 0.1과 3으로 호출해 되풀이를 비교하세요.
2. `TEXT`에 새 문장을 더하고 어떤 확률이 바뀌는지 보세요.
3. `gpt_parts`에서 `d`를 두 배로 하고 실행하기 전에 새 총합을 예측하세요.
