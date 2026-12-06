# 지식 도우미 (A Knowledge Assistant)

> 내 문서에서만 답하고 출처를 밝히고 맞는 내용이 없으면 "not found"라고 말하는 작은 RAG 도우미를 만듭니다.

**유형:** 만들기   **선수 지식:** 18/01 챗봇   **시간:** 약 15분

![지식 도우미 (A Knowledge Assistant) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

지식 도우미는 기억이 아니라 내가 가진 문서에서 답해요. 사서가 모든 쪽을 작은 쪽지로 자르고 늘어놓은 다음 질문과 낱말이 가장 잘 맞는 쪽지를 고른다고 해 보세요. 답은 그 쪽지에서 읽고 어느 쪽인지도 말해 줘요. 가까운 쪽지가 하나도 없으면 사서는 거기에 없다고 말해요.

## 핵심 용어

- **Chunk**: 문서를 잘라 따로 찾고 읽을 수 있게 만든 짧은 조각입니다.
- **Embedding**: 글을 나타내는 숫자 목록으로 비슷한 글은 비슷한 목록을 갖습니다.
- **Retrieval**: 질문의 embedding과 가장 가까운 embedding을 가진 chunk를 고르는 일입니다.
- **Citation**: 답이 나온 문서와 chunk 번호를 가리키는 표시입니다.
- **Recall at k**: 답이 되는 글이 상위 k개 chunk 안에 들어 있는 질문의 비율입니다.

## 문제

고객은 반품과 배송과 보증과 관리 방법을 물어요. 답은 짧은 문서 네 개에 있어요. 그 문서에서만 답하고 답마다 출처를 보여 주고 문서에 없는 질문은 거절하려면 어떻게 해야 할까요?

## 개념

모델은 retrieval이 건네준 것만 되풀이해야 하므로 chunk의 품질이 답의 품질을 정합니다.

[![chunk마다 점수 막대가 자라 하나가 뽑히고 엉뚱한 질문에서는 하나도 뽑히지 않는 영상](../assets/clip.gif)](../assets/clip.mp4)

*질문 하나가 모든 chunk에 점수를 매깁니다. 축구 질문은 어느 chunk에도 점수를 받지 못해서 답은 not found입니다.*

![문서가 chunk와 vector를 거쳐 출처 있는 답이 되는 흐름](../assets/diagram-rag-pipeline.gif)

*답은 기억이 아니라 chunk만으로 합니다.*

![점수 하한이 답과 not found를 가르는 갈림길](../assets/diagram-not-found.gif)

*틀린 추측은 답이 없는 것보다 나쁩니다.*

![chunk 크기 둘의 recall](../assets/fig-recall-by-chunk-size.gif)

*80자로 자르면 첫 번째 자리에서 답의 절반을 잃습니다.*

<details><summary>The math (optional)</summary>

chunk는 40자씩 겹칩니다. 80자로 자르면 문서 네 개가 chunk 30개가 되고 질문 6개 가운데 답이 되는 글이 1등 chunk에 들어 있는 비율은 0.50이며 상위 3개에는 0.83입니다. 200자로 자르면 chunk가 9개이고 두 recall이 모두 1.00입니다.

낱말의 chunk 가중치는 등장 횟수에 `log(N / df) + 1`을 곱한 값이고 그 뒤 vector를 정규화합니다. 가장 좋은 chunk의 cosine 점수가 0.15에 닿아야 하고 아니면 답은 "not found"입니다. 축구 질문의 점수는 0.00입니다.

</details>

## 만들기

겹치게 자르고 낱말에 가중치를 주고 cosine 점수로 chunk의 순위를 매깁니다.

```python
def chunk(text, size, overlap):
    step = size - overlap
    return [text[i:i + size] for i in range(0, max(len(text) - overlap, 1), step)]

def retrieve(ix, question, k=3):
    scores = ix["mat"] @ embed(question, ix["index"], ix["idf"])
    return [(float(scores[j]), *ix["items"][j]) for j in np.argsort(-scores)[:k]]

def answer(ix, question, k=3, min_score=0.15):
    score, src, i, text = retrieve(ix, question, k)[0]
    return "not found" if score < min_score else f"{text.strip()} [{src}#{i}]"
```

`recall_at(size, k)`는 답이 되는 글이 상위 k개 chunk에 들어가는 질문을 셉니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/18-real-world-ai-projects/02-a-knowledge-assistant -q
python3 phases/18-real-world-ai-projects/02-a-knowledge-assistant/code/main.py
```

## 실제 도구로 보기

실제 도우미는 이 낱말 가중치 vector를 학습된 embedding 모델로 바꾸고 vector database에 저장합니다. 점검 방법은 같습니다. 직접 적어 둔 질문으로 recall at k를 봅니다.

Sources: [RAG paper](https://arxiv.org/abs/2005.11401),
[Sentence Transformers quickstart](https://www.sbert.net/docs/quickstart.html).

## 결과물

`outputs/skill-rag-assistant-check.md`는 RAG 도우미가 chunk 나누기와 citation과 not-found 규칙과 recall 점검을 갖췄는지 점검합니다.

## 연습 문제

1. 문서 하나와 그에 대한 질문을 추가하고 `recall_at`을 돌려 보세요.
2. 500자로 잘라 보고 답의 길이를 비교하세요.
3. `min_score`를 0.3으로 올리고 어느 실제 질문이 "not found"가 되는지 찾으세요.
