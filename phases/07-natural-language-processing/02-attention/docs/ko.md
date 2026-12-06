# 어텐션 (Attention)

> 모든 낱말이 다른 모든 낱말을 보고 무엇이 중요한지 정하게 합니다.

**유형:** 만들기   **선수 지식:** 토큰과 임베딩, 순서 속의 기억   **시간:** 약 15분

![어텐션 (Attention) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

글을 읽으면서 낱말마다 그것을 설명해 주는 앞쪽 낱말들을 돌아본다고 해 봐요. 모두 똑같이 보지는 않아요. 어떤 낱말은 오래 보고 어떤 낱말은 슬쩍만 봐요.

어텐션은 이것을 숫자로 해요. 낱말마다 질문을 하나 던지고 모든 낱말을 답으로 채점한 다음 가장 잘 맞는 쪽으로 기운 섞음을 가져와요.

## 핵심 용어

- **Query**: 한 token이 무엇을 찾는지 나타내는 vector입니다.
- **Key**: token이 무엇을 내놓는지 나타내며 query와 맞춰 보는 vector입니다.
- **Value**: token이 골라졌을 때 넘겨주는 내용입니다.
- **Attention**: key가 query와 얼마나 맞는지로 가중치를 준 value의 섞음입니다.
- **Transformer**: attention과 작은 feed-forward 층을 가진 블록을 쌓은 구조입니다.

## 문제

recurrent network는 기억을 한 걸음씩 넘기므로 먼 낱말은 흐려집니다. 긴 문장을 읽을 때 낱말이 아무리 멀리 있어도 그것을 설명하는 낱말에 바로 닿으려면 어떻게 해야 할까요?

## 개념

attention은 모든 key를 query와 채점하고 점수를 합이 1인 가중치로 바꿔서 value의 가중 섞음을 돌려줍니다.

[![query가 고리를 따라 돌고 가중치가 따라가는 영상](../assets/clip.gif)](../assets/clip.mp4)

*query가 돌면 가중치가 가장 가까운 낱말로 옮겨 갑니다.*

![점수 내기, softmax, 섞기](../assets/diagram-attention-steps.gif)

*세 단계로 query마다 섞음 하나가 나옵니다.*

![transformer 블록은 attention과 feed-forward 층을 더한다](../assets/diagram-transformer-block.gif)

*각 하위 층은 결과를 입력에 다시 더합니다.*

![세 가지 scale의 가중치와 크기에 따른 점수 분산](../assets/fig-scale-and-variance.gif)

*scale 덕분에 vector가 커져도 점수를 쓸 수 있습니다.*

<details><summary>The math (optional)</summary>

`attention(Q, K, V) = softmax(Q Kᵀ / √d) V`입니다. query가 고리의 cat 쪽을 가리키고 scale이 3이면 가중치는 cat 0.57, dog 0.33, bird 0.08입니다. scale이 20이면 cat 가중치는 0.97입니다.

크기 64인 무작위 vector의 원래 점수는 분산이 64 근처이고 √64 = 8로 나누면 약 1로 돌아옵니다. causal mask는 미래 위치에 -1e9 점수를 줘서 가중치가 0이 되게 합니다.

</details>

## 만들기

점수를 내고 가리고 softmax를 하고 섞습니다. 블록은 attention과 feed-forward 층을 각각 입력에 다시 더합니다.

```python
def attention(Q, K, V, scale=None, mask=None):
    s = (1 / np.sqrt(Q.shape[-1]) if scale is None else scale) * Q @ K.T
    if mask is not None:
        s = np.where(mask, s, -1e9)
    w = softmax(s)
    return w @ V, w

def block(x, P):
    a, _ = attention(x @ P["Wq"], x @ P["Wk"], x @ P["Wv"], mask=causal_mask(len(x)))
    x = x + a @ P["Wo"]
    return x + np.maximum(x @ P["W1"], 0) @ P["W2"]
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/07-natural-language-processing/02-attention -q
python3 phases/07-natural-language-processing/02-attention/code/main.py
```

## 실제 도구로 보기

PyTorch의 `torch.nn.MultiheadAttention`은 attention head 여러 개를 나란히 돌립니다. 무작위 tensor를 넣고 출력 모양을 `block`과 비교해 보세요.

Sources: [Attention Is All You Need](https://arxiv.org/abs/1706.03762),
[Bahdanau attention](https://arxiv.org/abs/1409.0473),
[PyTorch MultiheadAttention](https://pytorch.org/docs/stable/generated/torch.nn.MultiheadAttention.html).

## 결과물

`outputs/skill-attention-debug.md`는 transformer가 이상하게 굴 때 가중치와 mask와 위치를 점검하는 순서를 안내합니다.

## 연습 문제

1. `attention`을 `scale=0`으로 돌리고 가중치가 어떻게 되는지 말하세요.
2. `block`에서 `causal_mask`를 빼고 어떤 규칙을 깼는지 설명하세요.
3. 위치 코드 없이 `x`의 행을 섞으면 출력에서 무엇이 바뀌는지 말하세요.
