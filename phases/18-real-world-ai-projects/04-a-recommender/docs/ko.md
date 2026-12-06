# 추천기 (A Recommender)

> 좋아요 행렬로 추천기 세 개를 만들고 사용자마다 좋아요 하나를 숨겨서 인기 순위 기준선을 넘는 것만 남깁니다.

**유형:** 만들기   **선수 지식:** 18/02 지식 도우미   **시간:** 약 15분

![추천기 (A Recommender) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

추천기는 다음에 무엇을 좋아할지 맞히는 도구예요. 점원이 내가 고른 것을 보고 비슷한 손님이 고른 것을 가리켜 주는 모습을 떠올려 보세요.

점원이 잘하는지 보려면 내가 좋아한 것 하나를 몰래 숨기고 목록에 나오는지 봐요. 게으른 경쟁자는 "가장 인기 있는 상품"이라고 적힌 팻말이에요. 점원이 팻말을 못 이기면 점원을 돌려보내요.

## 핵심 용어

- **Popularity baseline**: 모든 사용자에게 전체에서 좋아요를 가장 많이 받은 항목을 보여 주는 추천기입니다.
- **Hold-out**: 추천기를 시험하려고 일부러 데이터에서 숨긴 좋아요 항목입니다.
- **Hit rate at k**: 숨긴 항목이 추천 상위 k개 안에 나오는 사용자의 비율입니다.
- **Item-item similarity**: 같은 사용자가 두 항목을 모두 좋아해서 둘이 비슷하다고 매기는 점수입니다.
- **Matrix factorization**: 좋아요 행렬을 사용자와 항목의 작은 숨은 요인으로 쪼갠 뒤 그 요인으로 점수를 다시 만드는 방법입니다.

## 문제

누가 무엇을 좋아했는지 담은 행렬이 있어요. 어느 방법을 내보내야 하고 가장 인기 있는 항목을 보여 주는 것보다 낫다는 것을 어떻게 알 수 있을까요?

## 개념

모든 방법을 같은 숨긴 항목으로 비교하고 사용자가 이미 좋아한 것은 절대 추천하지 않습니다.

[![사용자 한 명의 좋아요와 숨긴 항목과 방법별 상위 열 개를 보여 주는 영상](../assets/clip.gif)](../assets/clip.mp4)

*파란 칸은 좋아한 항목이고 점선 상자는 숨긴 항목입니다. 이 사용자는 item-item만 그 항목을 맞힙니다.*

![사용자마다 좋아요 하나를 숨기고 점수를 매겨 적중을 세는 흐름](../assets/diagram-holdout-flow.gif)

*모델은 숨긴 항목을 보지 못합니다.*

![item-item은 인기 기준선을 넘고 plain SVD는 넘지 못하는 관문](../assets/diagram-popularity-gate.gif)

*기준선이 곧 합격선입니다.*

![목록 길이 세 가지에서 방법 셋의 적중률](../assets/fig-hit-rate-by-method.gif)

*상위 5개에서는 item-item이 비길 뿐이고 상위 10개부터 앞섭니다.*

<details><summary>The math (optional)</summary>

좋아요는 합성 데이터입니다. 사용자 300명과 항목 60개와 취향 묶음 네 개가 있고 거의 모두가 좋아하는 항목이 여섯 개 있습니다. 좋아요가 3개 이상인 사용자는 289명이므로 숨긴 항목도 289개입니다.

상위 10개에서 적중은 인기 순위가 126이고 item-item이 174이고 plain SVD가 119이며 각각 0.44와 0.60과 0.41입니다. 상위 5개에서는 102와 104와 81입니다. 상위 20개에서는 166과 236과 179입니다.

사용자가 289명이면 0.44 근처 비율의 오차는 약 0.03입니다. 상위 10개의 차이 0.17은 그보다 훨씬 크고 상위 5개의 2건 차이는 잡음입니다.

</details>

## 만들기

모든 사용자에 대해 모든 항목의 점수를 매기고 이미 좋아한 항목을 가린 다음 상위 열 개를 고릅니다.

```python
def item_item(train):
    norm = np.linalg.norm(train, axis=0) + 1e-9
    sim = (train.T @ train) / np.outer(norm, norm)
    np.fill_diagonal(sim, 0)
    return train @ sim

def top_k(scores, train, k=10):
    s = scores.copy()
    s[train > 0] = -np.inf
    return np.argsort(-s, axis=1)[:, :k]
```

좋아요가 하나도 없는 사용자는 점수가 모두 0이므로 `top_k`가 그 사용자에게 인기 순위 목록을 줍니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/18-real-world-ai-projects/04-a-recommender -q
python3 phases/18-real-world-ai-projects/04-a-recommender/code/main.py
```

## 실제 도구로 보기

MovieLens 같은 실제 데이터와 `implicit` 같은 라이브러리 모델도 같은 점검에 들어갑니다. 하나를 숨기고 hit rate를 계산해 인기 순위와 비교합니다.

Sources: [GroupLens MovieLens datasets](https://grouplens.org/datasets/movielens/),
[implicit docs](https://benfred.github.io/implicit/),
[Neural Collaborative Filtering](https://arxiv.org/abs/1708.05031).

## 결과물

`outputs/skill-recommender-baseline-check.md`는 추천기가 hold-out과 인기 순위 기준선과 본 항목 제외를 갖췄는지 점검합니다.

## 연습 문제

1. SVD rank를 4에서 2와 8로 바꾸고 상위 10개에서 인기 순위를 넘는 rank를 적어 보세요.
2. 좋아요가 없는 사용자를 추가하고 무엇을 받는지 확인하세요.
3. 시드 다섯 개로 `compare`를 돌리고 차이의 범위를 보고하세요.
