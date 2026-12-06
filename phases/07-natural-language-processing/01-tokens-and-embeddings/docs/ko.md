# 토큰과 임베딩 (Tokens and Embeddings)

> 글을 조각과 숫자로 바꾸고 비슷한 낱말이 왜 서로 가까워지는지 봅니다.

**유형:** 만들기   **선수 지식:** 벡터와 행렬, 처음부터 만드는 신경망   **시간:** 약 15분

![토큰과 임베딩 (Tokens and Embeddings) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

모델은 글자가 아니라 숫자를 읽어요. tokenizer는 이미 아는 음절로 긴 낱말을 나누듯 글을 조각으로 자르고 조각마다 번호를 붙여요.

그다음 조각마다 짧은 숫자 목록을 줘요. 비슷한 문장에서 쓰이는 낱말은 비슷한 목록을 받아요. 목록이 어떤 낱말들이 서로 가까이 나오는지에서 만들어지기 때문이에요.

## 핵심 용어

- **Token**: 모델이 보는 글의 한 조각으로 낱말이나 낱말 일부나 글자 하나입니다.
- **Vocabulary**: 모델이 아는 모든 token의 목록으로 token마다 번호가 있습니다.
- **BPE**: byte-pair encoding입니다. 가장 흔한 이웃 쌍을 거듭 이어 붙여 token을 만듭니다.
- **Embedding**: token을 나타내는 짧은 숫자 목록으로 비슷한 token이 가까이 놓이게 배치합니다.
- **Cosine similarity**: 두 vector가 같은 방향을 얼마나 가리키는지를 -1에서 1로 나타낸 값입니다.

## 문제

모델은 날것의 낱말을 받을 수 없고 모든 낱말을 담은 목록도 없습니다. "walker" 같은 낱말은 학습에 한 번도 나오지 않았을 수 있습니다. 새 낱말에서도 뜻을 지키는 숫자로 글을 바꾸려면 어떻게 해야 할까요?

## 개념

모든 language model은 여기서 시작합니다. token은 모델이 무엇을 보는지 정하고 embedding은 무엇을 비슷하다고 여길지 정합니다.

[![글자가 단계마다 낱말 조각으로 합쳐지는 영상](../assets/clip.gif)](../assets/clip.mp4)

*합칠 때마다 가장 흔한 쌍이 이어 붙고 token 수가 줄어듭니다.*

![글이 token으로 나뉘고 vector로 바뀌는 흐름](../assets/diagram-text-to-vectors.gif)

*token은 vector로 바뀝니다.*

![BPE는 쌍을 세고 하나를 이어 붙이고 되풀이한다](../assets/diagram-bpe-loop.gif)

*반복 하나가 vocabulary 전체를 만듭니다.*

![병합 횟수에 따른 token 수와 낱말 vector 지도](../assets/fig-merges-and-map.gif)

*동물과 음식이 지도에서 갈라집니다.*

<details><summary>The math (optional)</summary>

첫 병합은 장난감 말뭉치에서 24번 나오는 `a` + `l`입니다. 7번 병합하면 글자 150개짜리 말뭉치가 token 48개로 줄고 `walking`은 `walk | ing`이 됩니다. 처음 보는 `walker`는 `walk | e | r`이 되므로 잃는 것이 없습니다.

embedding은 서로 2칸 안에 나오는 낱말을 세고 `max(log(p(w,c) / (p(w) p(c))), 0)`만 남긴 다음 SVD로 숫자 2개로 줄입니다. `cat`과 `dog`의 cosine은 0.9보다 크고 `cat`과 `apple`은 0.2보다 작습니다.

</details>

## 만들기

가장 흔한 쌍을 잇고 되풀이한 다음 그 순서를 아무 낱말에나 다시 적용합니다.

```python
def learn_bpe(words, n):
    words, merges = {tuple(w): f for w, f in words.items()}, []
    for _ in range(n):
        counts = pair_counts(words)
        merges.append(max(counts, key=counts.get))
        words = {merge(w, merges[-1]): f for w, f in words.items()}
    return merges

def encode(word, merges):
    w = tuple(word)
    for pair in merges:
        w = merge(w, pair)
    return w
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/07-natural-language-processing/01-tokens-and-embeddings -q
python3 phases/07-natural-language-processing/01-tokens-and-embeddings/code/main.py
```

## 실제 도구로 보기

Hugging Face `tokenizers` 라이브러리는 BPE를 큰 규모로 학습시킵니다. `WORDS`로 학습시키고 `walker`를 어떻게 나누는지 비교해 보세요.

Sources: [Hugging Face tokenizers](https://huggingface.co/docs/tokenizers/index),
[BPE for subword units](https://arxiv.org/abs/1508.07909),
[word2vec](https://arxiv.org/abs/1301.3781).

## 결과물

`outputs/skill-tokenizer-check.md`는 글이 token으로 어떻게 나뉘는지 보여 주고 글자 단위로 부서지는 낱말을 짚어 줍니다.

## 연습 문제

1. `learn_bpe(WORDS, 10)`을 돌리고 `encode("walking", ...)`이 무엇을 돌려주는지 말하세요.
2. "xyz"를 encode하고 왜 그래도 다 덮이는지 설명하세요.
3. `nearest("soup", vocab, E)`를 출력하고 음식인지 말하세요.
