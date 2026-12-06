# 직선을 맞추고 경계를 긋기 (Fit a Line, Draw a Boundary)

> supervised learning 두 가지입니다. 직선으로 숫자를 예측하고 경계로 범주를 고릅니다.

**유형:** 만들기   **선수 지식:** 벡터와 행렬, 미분과 gradient   **시간:** 약 20분

![직선을 맞추고 경계를 긋기 (Fit a Line, Draw a Boundary) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

선생님이 지난 시험 점수와 공부한 시간을 나란히 보여 줘요. 규칙을 찾아내면 새 학생의 점수를 짐작할 수 있어요. 이것이 supervised learning이에요. 정답이 붙은 예시로 배워요.

답이 숫자면 점들 사이로 직선을 그어요. 답이 범주면 집단 사이에 경계를 그어요. 어느 쪽이든 먼저 추측하고 실수가 줄 때까지 조금씩 고쳐요.

## 핵심 용어

- **Regression**: 점수처럼 숫자를 예측합니다.
- **Classification**: 합격 여부처럼 범주를 예측합니다.
- **Gradient descent**: 오차가 줄어드는 쪽으로 규칙을 조금씩 계속 고칩니다.
- **Baseline**: 평균만 말하는 것처럼 진짜 모델이 이겨야 하는 단순한 추측입니다.
- **Recall**: 실제 class 1 행 중 모델이 찾아낸 비율입니다.

## 문제

공부 시간과 점수가 있는 학생 30명과 두 집단으로 나뉜 점 80개가 있습니다. 규칙 하나가 두 경우 모두 단순한 baseline을 이길 수 있을까요?

## 개념

두 모델 모두 입력의 가중합입니다. regression은 그 합을 답으로 읽습니다. classification은 합을 sigmoid에 넣어 확률로 바꾸고 threshold에서 자릅니다.

[![gradient descent가 돌면서 직선과 경계가 자리 잡는 영상](../assets/clip.gif)](../assets/clip.mp4)

*위쪽은 직선의 오차가 1.79에서 0.14로 줄어드는 모습입니다. 아래쪽은 경계가 정확도 0.96에 이르고 찍기는 0.50에 머무는 모습입니다.*

![regression은 숫자를 classification은 범주를 답한다](../assets/diagram-two-answers.gif)

*배운 규칙 하나가 숫자나 범주로 답할 수 있습니다.*

![추측하고 재고 고치고 반복하는 순환](../assets/diagram-fit-by-steps.gif)

*한 번 돌 때마다 오차를 재고 규칙을 고치고 baseline을 확인합니다.*

![맞춘 직선과 threshold의 효과](../assets/fig-line-and-threshold.gif)

*직선은 오차를 12배 줄입니다. threshold를 낮추면 recall은 오르지만 정확도는 내려갈 수 있습니다.*

<details><summary>The math (optional)</summary>

직선은 y = wx + b입니다. 오차는 (wx + b - y)^2의 평균이고 한 걸음마다 w와 b를 그 오차의 기울기 반대쪽으로 옮깁니다.

분류기는 점수 z를 확률 p = 1 / (1 + e^-z)로 바꿉니다. 경계 위의 점은 z = 0이므로 p = 0.5입니다.

</details>

## 만들기

제곱 오차에 gradient descent를 쓰고 정확한 해로 확인합니다.

```python
r = w * x + b - y
w, b = w - lr * 2 * np.mean(r * x), b - lr * 2 * np.mean(r)
```

logistic 버전은 같은 반복에 sigmoid를 넣습니다.

```python
p = sigmoid(X @ w + b)
w, b = w - lr * X.T @ (p - y) / len(y), b - lr * np.mean(p - y)
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/05-machine-learning/01-fit-a-line-draw-a-boundary -q
python3 phases/05-machine-learning/01-fit-a-line-draw-a-boundary/code/main.py
```

## 실제 도구로 보기

실무에서는 scikit-learn의 `LinearRegression().fit(X, y)`나 `LogisticRegression().fit(X, y)`를 부릅니다. 그 계수를 `fit_line_exact()`와 비교해 보세요.

Sources: [scikit-learn linear models](https://scikit-learn.org/stable/modules/linear_model.html).

## 결과물

`outputs/skill-baseline-first.md`는 모델이 단순한 baseline을 이긴다는 것을 먼저 증명하게 합니다.

## 연습 문제

1. `lr`을 5로 올리고 오차를 보세요. 왜 줄지 않고 커질까요?
2. recall이 1.0이 되는 threshold를 찾고 그때의 정확도를 읽으세요.
3. 점 구름에 잡음을 더하고 정확도가 0.50을 이기지 못하는 지점을 찾으세요.
