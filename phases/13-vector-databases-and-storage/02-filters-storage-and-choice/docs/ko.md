# 필터와 저장과 선택 (Filters, Storage and Choice)

> 규칙이 붙은 검색을 정직하게 지키고 vector를 감당할 수 있는 비용으로 저장하는 방법을 만들어 봅니다.

**유형:** 만들기   **선수 지식:** 벡터 인덱스 처음부터 만들기   **시간:** 약 15분

![필터와 저장과 선택 (Filters, Storage and Choice) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

가게 직원에게 내 취향에 가장 가까운 셔츠 다섯 벌을 달라고 하되 사이즈는 하나만 정했다고 해 보세요. 직원이 가장 가까운 다섯 벌을 먼저 집고 사이즈가 틀린 것을 빼면 한 벌만 남거나 하나도 안 남을 수 있어요.

직원이 맞는 사이즈를 먼저 따로 모은 다음 그중에서 가장 가까운 다섯 벌을 고르면 언제나 다섯 벌이 손에 들려요. 순서가 결과가 모자라는지를 정해요.

## 핵심 용어

- **Metadata filter**: 사이즈나 날짜처럼 항목의 라벨에 거는 규칙으로 모든 결과가 통과해야 합니다.
- **Selectivity**: filter를 통과하는 항목의 비율입니다. 비율이 작으면 엄격한 filter입니다.
- **Post-filter**: 먼저 검색하고 규칙을 통과하지 못한 결과를 나중에 버립니다.
- **Pre-filter**: 먼저 규칙을 적용하고 통과한 항목 안에서만 검색합니다.
- **Quantization**: 각 숫자를 더 적은 비트로 저장해 메모리를 아끼는 방법이고 작은 반올림 오차가 생깁니다.

## 문제

상점 검색은 재고가 있는 상품만 가장 가까운 다섯 개로 돌려줘야 합니다. 그런데 화면에 두 개만 나오거나 하나도 안 나올 때가 있습니다. 같은 검색이 어떤 filter에서는 잘 되고 어떤 filter에서는 실패하는 이유는 무엇일까요?

## 개념

실제 AI 제품은 고객이나 날짜나 언어 같은 filter를 걸고 검색하는 일이 거의 항상이라 filter와 검색의 순서가 결과가 모자라는지를 정합니다.

[![filter가 점의 100%에서 2%로 조여지며 사후 filter의 결과가 사라지는 영상](../assets/clip.gif)](../assets/clip.mp4)

*filter가 조여지면 검색 뒤 filter는 결과가 0개로 줄고 검색 앞 filter는 다섯 개를 지킵니다.*

![filter와 검색의 두 가지 순서](../assets/diagram-order.png)

*같은 filter에 다른 순서입니다.*

![PostgreSQL과 관리형 서비스와 전용 엔진 중 고르는 갈림길](../assets/diagram-choice.png)

*내 데이터가 이미 있는 곳에서 출발합니다.*

![filter 비율에 따른 결과 수와 float32 대 int8 메모리](../assets/fig-filters-and-memory.png)

*post-filter는 결과가 바닥나고 int8은 메모리의 4분의 3을 아낍니다.*

<details><summary>The math (optional)</summary>

filter가 점의 s 비율을 무작위로 남기면 가장 가까운 다섯 개가 각각 확률 s로 통과합니다. post-filter는 약 5s개를 돌려줍니다.
5 × 0.25 = 1.25이고 질의 60개의 측정 평균은 1.32입니다. pre-filter는 통과한 점이 5개 이상이면 언제나 5개를 돌려줍니다.

메모리는 n × dim × 숫자당 바이트입니다. 1,000,000 × 768 × 4 = 3,072,000,000바이트가 float32이고 int8은 768,000,000바이트입니다.

int8은 가장 큰 숫자를 127에 맞추므로 반올림 오차는 한 칸의 절반 이하입니다.
레슨의 16개 숫자짜리 vector에서 recall은 0.975를 유지합니다.

</details>

## 만들기

두 filter는 같은 nearest 검색을 씁니다. 순서만 다릅니다.

```python
def post_filter(points, tags, q, k, s):
    return [i for i in nearest(points, q, k) if tags[i] < s]

def pre_filter(points, tags, q, k, s):
    return nearest(points, q, k, [i for i in range(len(points)) if tags[i] < s])
```

`to_int8`은 가장 큰 숫자를 127에 맞추고 모든 숫자를 정수 한 칸으로 반올림합니다.

```python
scale = max(abs(x) for v in vecs for x in v) / 127
codes = [[round(x / scale) for x in v] for v in vecs]
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/13-vector-databases-and-storage/02-filters-storage-and-choice -q
python3 phases/13-vector-databases-and-storage/02-filters-storage-and-choice/code/main.py
```

## 실제 도구로 보기

Qdrant는 payload filter를 검색이 끝난 뒤가 아니라 검색하는 동안 적용합니다. Pinecone은 vector마다 metadata를 저장하는 관리형 vector database입니다.
Weaviate는 keyword 점수와 vector 점수를 섞는 hybrid search를 더합니다. pgvector는 PostgreSQL에 vector 열을 더해서 일반 SQL filter를 그대로 씁니다. `pre_filter`와 비교해 보세요.

Sources: [Qdrant concepts](https://qdrant.tech/documentation/concepts/),
[Pinecone overview](https://docs.pinecone.io/guides/get-started/overview),
[Weaviate documentation](https://docs.weaviate.io/weaviate),
[pgvector README](https://github.com/pgvector/pgvector).

## 결과물

`outputs/skill-choose-a-vector-store.md`는 filter 순서와 메모리 크기와 vector를 둘 곳을 점검합니다.

## 연습 문제

1. `post_filter`가 버리기 전에 `4 * k`개를 가져오게 바꾸고 25%에서 측정하세요.
2. filter 비율을 0.005로 두면 통과하는 점이 세 개쯤입니다. `pre_filter`가 무엇을 돌려주는지 말하세요.
3. 숫자 384개짜리 vector 천만 개의 float32 메모리를 손으로 계산한 다음 `vector_bytes`로 확인하세요.
