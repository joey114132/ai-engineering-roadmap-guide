# 정직한 점수와 튜닝 (Honest Scores and Tuning)

> 모델이 본 적 없는 행으로 점수를 매기고 마지막 시험을 엿보지 않고 설정을 고릅니다.

**유형:** 만들기   **선수 지식:** 직선을 맞추고 경계를 긋기   **시간:** 약 20분

![정직한 점수와 튜닝 (Honest Scores and Tuning) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

시험 문제를 미리 본 학생은 아무것도 배우지 않고도 만점을 받을 수 있어요. 모델도 같아요. 훈련에 쓴 행에서 받은 점수는 별로 알려 주는 것이 없어요.

그러니 일부 행을 잠가 두세요. 나머지로 튜닝하고 잠가 둔 행은 마지막에 한 번만 열어서 보고할 점수를 얻어요.

## 핵심 용어

- **Overfitting**: 훈련 행에 너무 꼭 맞춰서 새 행에서는 더 못하는 것입니다.
- **Validation set**: 설정을 비교하는 데 쓰고 모델을 맞추는 데는 쓰지 않는 행입니다.
- **Cross-validation**: 떼어 놓는 조각을 돌려 가며 점수를 평균냅니다.
- **Hyperparameter**: 다항식 차수처럼 맞추기 전에 고르는 설정입니다.
- **Test set**: 마지막 점수 한 번을 위해 봉인해 둔 행입니다.

## 문제

잡음이 낀 점 60개가 있습니다. 차수가 높은 다항식은 언제나 훈련 점에 더 잘 맞습니다. 어느 차수를 믿어야 하고 어떤 점수를 정직하게 보고할 수 있을까요?

## 개념

먼저 나눕니다. 개발용 행 30개와 봉인한 시험용 행 30개입니다. 개발용 행 안에서는 5-fold cross-validation이 맞춤에 쓰이지 않은 조각으로 차수마다 점수를 매깁니다.

[![차수가 오르면 곡선이 점에 붙고 검증 오차는 올라가는 영상](../assets/clip.gif)](../assets/clip.mp4)

*차수 1에서 9까지 훈련 오차는 0.08 근처에서 평평해집니다. 검증 오차는 차수 4에서 바닥을 찍고 120까지 치솟습니다.*

![개발용 행과 봉인한 시험용 행](../assets/diagram-split-plan.png)

*시험용 행은 한 번만 엽니다.*

![차수를 시도하고 떼어 둔 조각으로 점수를 매겨 가장 좋은 것을 남기는 순서](../assets/diagram-tuning-loop.png)

*모든 차수가 같은 5-fold 시험을 받습니다.*

![차수별 훈련 오차와 검증 오차 그리고 엿보기 효과](../assets/fig-validation-and-peeking.png)

*무작위 추측기 300개 중 최고는 고르는 데 쓴 행에서 0.80이지만 새 행에서는 0.50입니다.*

<details><summary>The math (optional)</summary>

5-fold에서는 모든 행이 정확히 한 번씩 떼어집니다. 교차 검증 오차는 떼어 둔 조각 5개의 평균제곱오차를 평균낸 값입니다.

동전 던지기 추측기 300개가 라벨 20개를 맞히면 가장 좋은 것은 운만으로 0.5를 훨씬 넘습니다. 한 집합에서 승자를 뽑고 같은 집합에서 보고하면 점수가 부풀려집니다.

</details>

## 만들기

cross-validation은 떼어 둔 조각을 도는 반복문입니다.

```python
for val in folds(len(x), k):
    tr = np.setdiff1d(np.arange(len(x)), val)
    errs.append(mse(fit(x[tr], y[tr], d), x[val], y[val]))
```

개발용 행에서 차수를 고르고 봉인한 행은 한 번만 채점합니다.

```python
d = pick(xd, yd)
print(mse(fit(xd, yd, d), xt, yt))
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/05-machine-learning/03-honest-scores-and-tuning -q
python3 phases/05-machine-learning/03-honest-scores-and-tuning/code/main.py
```

## 실제 도구로 보기

실무에서는 scikit-learn의 `cross_val_score`와 `GridSearchCV`를 부릅니다. 같은 행에서 그 최적 차수가 `pick()`과 같은지 확인해 보세요.

Sources: [scikit-learn cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html).

## 결과물

`outputs/skill-honest-evaluation.md`는 평가에 누수와 엿보기가 있는지 점검합니다.

## 연습 문제

1. `k`를 3으로 바꾸고 고른 차수가 움직이는지 보세요.
2. 봉인한 행을 차수 1에서 9까지 채점해서 검증 곡선과 비교하세요.
3. `peeking_gap`의 `n_models`를 3000으로 올리세요. 고르는 데 쓴 행의 점수가 오를까요?
