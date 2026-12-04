# 벡터와 행렬 (Vectors and Matrices)

> 행렬이 모든 점을 어떻게 옮기는지 보고 행렬이 돌리지 않는 방향을 찾아봅니다.

**유형:** 만들기   **선수 지식:** 고등학교 수준 대수   **시간:** 약 15분

![벡터와 행렬 (Vectors and Matrices) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

matrix는 판 위의 모든 점을 한꺼번에 옮기는 규칙이에요. 고무판 한가운데를 핀으로 꽂고 서로 반대쪽 모서리 둘을 바깥으로 잡아당겨 보세요. 핀에서 판 위의 한 점까지 그은 화살표는 그 점을 따라 움직여요.

대부분의 화살표는 길어지면서 당기는 쪽으로 기울어요. 당기는 방향 바로 위에 놓인 화살표는 길어지기만 해서 자기 직선 위에 그대로 있어요. 그 화살표가 eigenvector예요.

## 핵심 용어

- **Vector**: 점의 위치나 AI 모델이 낱말 하나에 쓰는 숫자처럼 숫자를 한 줄로 늘어놓은 것입니다.
- **Matrix**: 숫자를 격자로 늘어놓은 것으로 들어오는 모든 vector를 정해진 규칙 하나로 다른 vector로 바꿉니다.
- **Eigenvector**: 행렬이 늘리기만 하는 방향입니다. 화살표가 돌아가지 않고 같은 직선 위에 나옵니다.
- **Eigenvalue**: eigenvector가 몇 배로 길어져 나오는지입니다. 음수이면 방향도 뒤집힙니다.
- **Determinant**: 행렬이 넓이를 몇 배로 바꾸는지입니다. 0이면 판이 납작하게 눌린 것입니다.

## 문제

neural network의 layer는 낱말 하나에 대한 숫자 목록을 다른 숫자 목록으로 바꿉니다. 그 layer가 곧 행렬입니다. 입력을 하나씩 다 넣어 보지 않고 주어진 행렬이 무엇을 하는지 알 수 있을까요?

## 개념

layer는 행렬이므로 행렬이 화살표에 하는 일이 곧 layer가 데이터에 하는 일입니다.

[![행렬이 격자를 한 대각선 방향으로 잡아당기는 영상](../assets/clip.gif)](../assets/clip.mp4)

*핀으로 고정한 격자를 한 대각선 방향으로 잡아당깁니다. 초록은 길어지기만 하고 파랑은 기웁니다.*

![layer가 입력 vector에 행렬 하나를 적용하는 흐름](../assets/diagram-layer-flow.png)

*행렬 하나가 들어오는 모든 vector에 작용합니다.*

![두 방향의 화살표는 자기 직선을 지킨다](../assets/diagram-eigen-cases.png)

*두 방향만 자기 직선을 지킵니다.*

![입력 방향에 따른 회전과 늘어남](../assets/fig-turn-and-stretch.png)

*회전은 정확히 두 방향에서 0이고 그 방향에서 늘어남이 극단입니다.*

<details><summary>The math (optional)</summary>

행렬과 vector의 곱은 `Ax`입니다. `B`를 먼저 적용하고 `A`를 나중에 적용하는 것은 행렬 `AB` 하나와 같고 `AB`는 `BA`와 다릅니다. eigenvector는 `Av = λv`를 만족합니다.

성분이 a, b, c, d인 2 by 2 행렬의 eigenvalue는 `λ² - (a+d)λ + (ad - bc) = 0`의 해입니다. 여기서 `A = [[1.5, 0.5], [0.5, 1.5]]`이므로 `λ² - 3λ + 2 = 0`에서 `λ = 2`와 `λ = 1`이 나오고 eigenvector는 (1, 1)과 (1, -1) 방향입니다.

화살표 (1, 0)은 두 직선 어디에도 없습니다. (1.5, 0.5)로 가서 18.4도 돌아갑니다. determinant는 2 곱하기 1이라 2이고 단위 정사각형은 넓이 2가 됩니다. `A`를 반복하면 모든 화살표가 (1, 1) 쪽으로 기웁니다.

</details>

## 만들기

출력 숫자 하나는 한 행과 vector의 내적입니다. `B`를 먼저 하고 `A`를 나중에 하는 것은 행렬 하나 `matmul(A, B)`입니다.

```python
def matvec(A, x):
    return [dot(row, x) for row in A]

def matmul(A, B):
    cols = [matvec(A, [row[j] for row in B]) for j in range(len(B[0]))]
    return [[col[i] for col in cols] for i in range(len(A))]
```

3 by 2 행렬에 길이 2인 vector를 곱하면 길이 3이 나옵니다. 길이가 다르면 shape 오류를 냅니다.

`eig2()`는 eigenvalue를 구한 다음 각각의 단위 eigenvector를 찾습니다. 순수한 회전에는 둘 다 없어서 오류를 냅니다.

```python
lam = (a + d) / 2 + s * math.sqrt((a + d) ** 2 / 4 - (a * d - b * c))  # s is +1 or -1
v = [b, lam - a]  # solves (A - lam I) v = 0 when b is not zero
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/01-mathematics-and-foundations/01-vectors-and-matrices -q
python3 phases/01-mathematics-and-foundations/01-vectors-and-matrices/code/main.py
```

## 실제 도구로 보기

NumPy는 어떤 크기에서도 `A @ x`와 `np.linalg.eig(A)`로 같은 일을 합니다. `eig2`와 비교해 보세요. NumPy는 eigenvalue를 정렬하지 않고 부호를 뒤집어 돌려줄 수 있습니다.

Sources: [numpy.linalg.eig](https://numpy.org/doc/stable/reference/generated/numpy.linalg.eig.html),
[Mathematics for Machine Learning](https://mml-book.github.io/).

## 결과물

`outputs/skill-matrix-shape-check.md`는 곱의 shape와 순서를 확인하고 행렬이 늘리기만 하는 방향을 찾아 줍니다.

## 연습 문제

1. `[[2, 0], [0, 1]]`을 넣고 `eig2`를 돌리기 전에 eigenvector를 예측하세요.
2. `matmul`에서 `A`와 `B`를 바꾸고 달라지는 점을 설명하세요.
3. `[[0, -1], [1, 0]]`을 넣고 `eig2`가 왜 오류를 내는지 말하세요.
