# 한꺼번에 계산하는 배열 (Arrays That Think in Bulk)

> 숫자 표 전체에 연산 하나를 한 번에 적용하는 법과 그것을 가능하게 하는 shape 규칙을 배웁니다.

**유형:** 만들기   **선수 지식:** 벡터와 행렬   **시간:** 약 15분

![한꺼번에 계산하는 배열 (Arrays That Think in Bulk) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

선생님이 반 전체의 점수를 고치는 일을 떠올려 보세요. 점수마다 손으로 다시 계산하지 않고 "모두에게서 반 평균을 빼요"라고 한 번 말해요. 그 지시 하나가 모든 줄에 적용돼요.

배열도 같아요. 표 전체에 대한 지시를 한 번 주면 라이브러리가 모든 행에 되풀이해서 직접 쓴 반복문보다 훨씬 빨라요.

## 핵심 용어

- **Shape**: 숫자 격자의 행과 열 등이 몇 개인지를 (6, 2)처럼 묶음으로 적은 것입니다.
- **Array**: 같은 종류의 숫자를 정해진 shape의 격자로 늘어놓은 덩어리입니다.
- **Broadcasting**: 작은 배열을 큰 배열에 맞춰 늘려서 함께 계산하게 하는 것입니다.
- **Standardize**: 열마다 평균을 0으로 퍼짐을 같게 맞춰서 어느 열도 독차지하지 못하게 합니다.
- **Axis**: 연산이 진행되는 방향입니다. 예를 들어 행을 따라 내려가는 방향입니다.

## 문제

이메일 여섯 통이 길이와 링크 수 두 숫자로 적혀 있습니다. 이메일 0과 가장 비슷한 것을 찾고 싶은데 길이는 수백이고 링크는 한 자리 수입니다. 어느 숫자가 결과를 정할까요?

## 개념

모델 입력은 거의 모두 배열이므로 속도와 맞는 shape가 데이터 준비를 몇 줄로 끝낼지 반복문으로 만들지 정합니다.

[![원래 단위에서 표준화한 단위로 옮겨 가는 점 여섯 개](../assets/clip.gif)](../assets/clip.mp4)

*열마다 크기를 맞추면 이메일 0과 가장 가까운 이웃이 이메일 1에서 이메일 2로 바뀝니다.*

![평균 행 하나를 모든 행에 쓰는 흐름](../assets/diagram-stretch-mean.png)

*평균 행은 복사되지 않고 모든 행에 걸쳐 늘어납니다.*

![브로드캐스팅 규칙](../assets/diagram-broadcast-rule.png)

*크기는 같거나 1이어야 하며 오른쪽부터 확인합니다.*

![표준화 전후의 거리](../assets/fig-nearest-before-after.png)

*원래 거리는 길이를 따라가고 표준화한 거리는 두 열을 모두 반영합니다.*

<details><summary>The math (optional)</summary>

길이의 평균은 1545 / 6 = 257.5이고 링크 수의 평균은 28 / 6 = 4.67입니다. 퍼짐(표준편차)은 길이가 122.7이고 링크가 2.98입니다.

원래 단위로 이메일 0에서 이메일 1까지는 √(5² + 8²) = 9.43이고 이메일 2까지는 70이라서 길이가 이깁니다. 표준화하면 각각 2.68과 0.57입니다. 링크 8개가 이제 퍼짐의 2.7배로 계산되기 때문입니다.

</details>

## 만들기

`broadcast_shape`는 두 shape를 오른쪽부터 맞추고 크기 쌍마다 확인합니다. `standardize`는 한 줄이고 `standardize_loop`는 같은 일을 Python 반복문 세 번으로 합니다.

```python
def standardize(X):
    return (X - X.mean(axis=0)) / X.std(axis=0)
```

`pairwise`는 shape (n, 1, k)와 (1, n, k)를 써서 모든 거리를 한 번에 얻습니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/03-python-for-ai/01-arrays-that-think-in-bulk -q
python3 phases/03-python-for-ai/01-arrays-that-think-in-bulk/code/main.py
```

## 실제 도구로 보기

NumPy는 `np.broadcast_shapes`와 `keepdims=True`로 같은 일을 합니다. `(6, 2) - (6,)` 같은 shape 오류는 평균을 엉뚱한 axis로 냈다는 뜻입니다.

Sources: [NumPy broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html),
[numpy.broadcast_shapes](https://numpy.org/doc/stable/reference/generated/numpy.broadcast_shapes.html).

## 결과물

`outputs/skill-shape-check.md`는 배열 코드에서 shape와 axis의 실수를 찾아 조용히 틀린 숫자가 나오기 전에 잡아 줍니다.

## 연습 문제

1. `np.ones((5, 1, 3)) + np.ones((4, 1))`의 shape를 예측하고 확인하세요.
2. 실수로 `axis=1`로 표준화하고 결과가 왜 잘못인지 설명하세요.
3. `X`에 세 번째 열을 더해서 이메일 0의 가장 가까운 이웃이 바뀌는지 보세요.
