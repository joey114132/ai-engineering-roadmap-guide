# 벡터 인덱스 처음부터 만들기 (A Vector Index From Scratch)

> 수백만 개의 점을 몇 군데만 들여다보고 검색하는 방법을 만들고 그 대가를 재어 봅니다.

**유형:** 만들기   **선수 지식:** 벡터와 행렬   **시간:** 약 15분

![벡터 인덱스 처음부터 만들기 (A Vector Index From Scratch) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

서가를 하나하나 걸어 다니며 책을 찾으면 느려요. 도서관은 책을 먼저 구역으로 나눠 두고 내 주제와 가장 가까운 구역으로만 걸어가게 해요.

훨씬 적은 책을 보니 일찍 끝나요. 구역 경계 바로 건너편에 꽂힌 책은 옆 구역도 열어 보지 않으면 놓쳐요. 더 많은 구역을 볼수록 맞는 책을 더 많이 찾지만 걷는 일도 늘어요.

## 핵심 용어

- **Vector**: 문장 같은 항목을 공간의 한 점으로 나타내는 숫자 목록입니다.
- **Nearest neighbour**: 저장된 점 중에서 질의 점과 가장 가까운 점입니다.
- **Index**: 검색이 대부분의 점을 건너뛸 수 있도록 미리 만들어 두는 추가 구조입니다.
- **Inverted list**: index 안에서 가까운 점들을 묶은 한 그룹이고 중심으로 이름을 붙입니다.
- **Recall**: 검색이 진짜 nearest neighbour 중에서 실제로 찾아낸 비율입니다.
- **Probe count**: 검색이 몇 개의 list를 열어 보는지입니다. 많이 열수록 더 많이 찾지만 일도 늘어납니다.

## 문제

상점에 상품 vector가 수백 개 있고 고객의 질의가 들어옵니다. 질의를 모든 vector와 비교하면 되지만 상품이 늘 때마다 느려집니다. 검색이 대부분의 vector를 건너뛰고도 맞는 것을 찾으려면 어떻게 해야 할까요?

## 개념

실제 AI 제품은 수백만 개의 vector를 검색하므로 recall이 조금 떨어지는 대신 일을 훨씬 줄입니다.

[![질의가 list를 한 개 두 개 세 개 열어 가며 이웃을 찾는 영상](../assets/clip.gif)](../assets/clip.mp4)

*list를 더 열수록 더 많은 점이 밝아지고 검색은 진짜 이웃 다섯 개를 모두 찾습니다.*

![점들이 가장 가까운 중심의 list로 묶이는 흐름](../assets/diagram-build.png)

*질의가 오기 전에 한 번 만듭니다.*

![질의가 중심의 순위를 매기고 가까운 list만 훑는 흐름](../assets/diagram-search.png)

*질의마다 list 몇 개만 봅니다.*

![열어 본 list 수에 따른 recall과 거리 계산 횟수](../assets/fig-recall-and-work.png)

*list 세 개에서 recall이 크게 오르는 동안 일은 적게 남습니다.*

<details><summary>The math (optional)</summary>

전수 검색은 질의마다 거리를 N번 계산합니다. index는 중심의 순위를 매기는 L번에 probe한 list의 점들을 더한 만큼 계산합니다. 여기서 N = 600이고 L = 12입니다.

질의 60개와 이웃 5개 기준으로 probe 한 번은 평균 56번 계산하고 recall 0.88입니다. 두 번은 107번이고 0.99에 이릅니다.

세 번은 160번이고 1.00에 이르러 전수 검색 일의 4분의 1을 조금 넘습니다. list 12개를 모두 열면 612번 계산해서 전수 검색과 똑같은 답이 나옵니다.

</details>

## 만들기

전수 검색은 모든 점을 거리순으로 정렬합니다. index는 probe한 list 안의 점만 정렬합니다.

```python
def brute(points, q, k):
    return sorted(range(len(points)), key=lambda i: d2(points[i], q))[:k]

def search(index, points, q, k, nprobe):
    centres, lists = index
    probed = sorted(range(len(centres)), key=lambda j: d2(q, centres[j]))[:nprobe]
    cand = [i for j in probed for i in lists[j]]
    return sorted(cand, key=lambda i: d2(points[i], q))[:k]
```

`build`는 k-means 몇 회로 중심을 고른 다음 각 점을 가장 가까운 중심 밑에 넣습니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/13-vector-databases-and-storage/01-a-vector-index-from-scratch -q
python3 phases/13-vector-databases-and-storage/01-a-vector-index-from-scratch/code/main.py
```

## 실제 도구로 보기

Chroma는 Python 프로세스 안에서 실행되거나 작은 서버로 실행됩니다. Qdrant는 Rust로 쓴 vector 검색 엔진입니다.
Milvus는 여러 종류의 index를 제공하고 여러 기계로 확장할 수 있습니다. 어느 것이든 `evaluate`가 내는 recall과 거리 계산 횟수와 비교해 보세요.

Sources: [Chroma docs](https://docs.trychroma.com/),
[Qdrant concepts](https://qdrant.tech/documentation/concepts/),
[Milvus documentation](https://milvus.io/docs).

## 결과물

`outputs/skill-tune-vector-search.md`는 전수 검색과 비교해 recall을 재고 목표에 닿을 때까지 probe 수를 올립니다.

## 연습 문제

1. `LISTS`를 6으로 바꾸고 probe 한 번의 recall이 오를지 내릴지 예측하세요.
2. `K`를 10으로 바꾸고 probe 한 번 두 번 세 번의 `evaluate` 결과를 비교하세요.
3. `LISTS`를 1로 두고 검색이 무엇이 되는지 말하세요.
