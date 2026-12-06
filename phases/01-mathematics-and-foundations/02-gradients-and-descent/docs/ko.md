# 기울기와 경사 하강법 (Gradients and Descent)

> 모델이 기울기를 느끼며 아래로 내려가 가장 좋은 설정을 찾는 방법을 배웁니다.

**유형:** 만들기   **선수 지식:** 고등학교 수준 대수, 벡터와 행렬   **시간:** 약 15분

![기울기와 경사 하강법 (Gradients and Descent) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

gradient descent는 아래쪽으로 한 걸음씩 되풀이해서 내려가 loss의 가장 낮은 곳을 찾는 방법이에요. 안개 낀 언덕에서는 발밑이 어느 쪽으로 기울었는지만 느낄 수 있고 더 가파른 곳에서는 걸음을 더 크게 내디뎌요.

걸음 폭이 너무 크면 골짜기 바닥을 넘어서 반대쪽 비탈의 더 높은 곳에 내려앉아요. 그 비탈은 더 가팔라서 다음 걸음은 더 커지고 더 높은 곳에 닿아요.

## 핵심 용어

- **Loss**: 모델이 얼마나 틀렸는지를 나타내는 숫자 하나입니다. 학습은 이 값을 작게 만들려고 합니다.
- **Gradient**: 설정마다 loss가 얼마나 기울어 있는지입니다. 위쪽을 가리키므로 반대로 걸어야 합니다.
- **Learning rate**: 기울기 한 단위당 얼마나 걸을지입니다. 흔히 lr로 씁니다.
- **Gradient descent**: loss가 더 줄지 않을 때까지 기울기를 재고 그 반대로 걷는 일을 되풀이합니다.
- **Curvature**: loss가 얼마나 급하게 휘는지입니다. 가장 급한 휘어짐이 안전한 learning rate의 상한을 정합니다.

## 문제

모델에는 수천 개의 설정이 있고 loss의 전체 모양은 아무도 볼 수 없습니다. 지금 서 있는 곳의 loss와 기울기만 계산할 수 있습니다. 그것만으로 바닥에 닿을 수 있을까요?

## 개념

학습은 loss 위의 하강이므로 learning rate가 모델이 배울지 기어갈지 터질지를 정합니다.

[![같은 골짜기를 세 가지 걸음 폭으로 내려가는 세 경로](../assets/clip.gif)](../assets/clip.mp4)

*회색은 기어가고 초록은 도착하고 주황은 걸음마다 더 멀리 튀어 나갑니다.*

![기울기를 재고 걷는 되풀이 흐름](../assets/diagram-descent-loop.gif)

*이 되풀이에는 지금 서 있는 곳의 기울기만 있으면 됩니다.*

![한 골짜기를 세 가지 걸음 폭으로 내려가는 결과](../assets/diagram-step-sizes.gif)

*너무 작으면 226걸음 0.1이면 21걸음 0.3이면 끝내 도착하지 못합니다.*

![학습률 네 가지의 걸음별 loss](../assets/fig-loss-by-rate.gif)

*0.25 아래에서는 loss가 줄고 그 위에서는 폭발합니다.*

<details><summary>The math (optional)</summary>

loss는 `f(x, y) = (x - 1)² + 4(y + 0.5)²`이고 바닥은 (1, -0.5)이며 (-2, 1.5)에서 시작하는 loss는 25입니다. 기울기는 `(2(x - 1), 8(y + 0.5))`이고 한 걸음은 `p - lr * 기울기`입니다.

한 걸음마다 바닥까지의 거리에 `1 - lr * c`가 곱해집니다. c는 curvature로 x 방향은 2이고 y 방향은 8입니다. `|1 - lr * c| < 1`일 때만 거리가 줄어서 `lr < 2 / 8 = 0.25`입니다. lr 0.1에서 곱해지는 값은 0.8과 0.2입니다. lr 0.3에서 y 방향 값은 -1.4라서 걸음마다 넘어가면서 커집니다.

</details>

## 만들기

기울기는 손으로 구해도 되고 각 숫자를 아주 조금 올렸다 내려서 구해도 됩니다. 뒤쪽 방법은 어떤 loss에도 통합니다.

```python
def num_grad(fn, p, h=1e-5):
    out = []
    for i in range(len(p)):
        up, down = list(p), list(p)
        up[i] += h
        down[i] -= h
        out.append((fn(up) - fn(down)) / (2 * h))
    return out
```

`step(p, g, lr)`은 각 숫자를 기울기 반대쪽으로 옮기고 `descend`는 그것을 되풀이합니다. `lr_limit()`은 0.25를 돌려줍니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/01-mathematics-and-foundations/02-gradients-and-descent -q
python3 phases/01-mathematics-and-foundations/02-gradients-and-descent/code/main.py
```

## 실제 도구로 보기

딥러닝 프레임워크는 automatic differentiation으로 기울기를 대신 구해 주고 SGD나 Adam 같은 optimizer가 걸음을 옮깁니다. `num_grad`를 그 정확한 기울기와 비교해 보세요.

Sources: [Dive into Deep Learning, calculus](https://d2l.ai/chapter_preliminaries/calculus.html),
[Adam: A Method for Stochastic Optimization](https://arxiv.org/abs/1412.6980).

## 결과물

`outputs/skill-learning-rate-check.md`는 학습 실행에서 learning rate가 너무 작거나 너무 큰지 확인합니다.

## 연습 문제

1. `CURVE`를 `[2.0, 20.0]`으로 바꾸고 새 `lr_limit()`을 예측하세요.
2. `[3.0, 3.0]`에서 lr 0.1로 `descend`를 돌려 loss가 처음 0.001 아래로 내려가는 걸음을 찾으세요.
3. 0에서 `lambda p: abs(p[0])`에 `num_grad`를 써 보고 거기서 기울기가 정해지지 않는 이유를 설명하세요.
