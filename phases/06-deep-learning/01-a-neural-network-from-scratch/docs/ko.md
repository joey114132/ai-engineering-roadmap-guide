# 처음부터 만드는 신경망 (A Neural Network from Scratch)

> 직선 하나로는 가를 수 없는 패턴을 작은 신경망이 스스로 익히는 모습을 지켜봅니다.

**유형:** 만들기   **선수 지식:** 벡터와 행렬, 기울기와 경사 하강   **시간:** 약 15분

![처음부터 만드는 신경망 (A Neural Network from Scratch) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

neural network는 입력을 추측으로 바꾸는 작은 다이얼을 쌓아 놓은 것이에요. 구슬을 두 항아리에 나눠 담는데 맞는 항아리가 두 가지 특징을 함께 봐야 정해진다고 해 보세요. 곧은 칸막이 하나로는 나눌 수 없어요.

hidden layer가 먼저 그림을 휘어서 칸막이 하나로 나눌 수 있게 만들어요. 추측이 틀리면 backpropagation이 모든 다이얼에 잘못의 몫을 돌려주고 다이얼마다 오차가 줄어들도록 조금씩 돌아가요.

## 핵심 용어

- **Hidden layer**: 최종 추측 전에 입력의 모양을 바꾸는 가운데 줄의 unit들입니다.
- **Activation**: 각 unit에 거는 휘어짐입니다(예: tanh). 층을 쌓아도 곡선을 배울 수 있게 합니다.
- **Loss**: 추측이 얼마나 틀렸는지 나타내는 숫자 하나입니다. 학습은 이 값을 낮추려 합니다.
- **Backpropagation**: chain rule을 거꾸로 돌려 모든 weight에 잘못의 몫을 나눠 주는 방법입니다.
- **Learning rate**: 한 번에 weight가 잘못의 몫을 따라 움직이는 크기입니다.

## 문제

XOR은 두 입력 중 정확히 하나만 켜졌을 때 참입니다. 그림으로 그리면 참인 두 점이 서로 반대편 모서리에 있어서 직선 하나는 항상 한 모서리를 틀립니다. 모델은 이것을 어떻게 배울 수 있을까요?

## 개념

실제 AI 모델도 규모만 클 뿐 같은 순환입니다. 추측하고 loss를 재고 잘못의 몫을 되돌려 보내 weight를 조금 고칩니다.

[![학습하는 동안 판정 영역이 네 점 둘레로 휘는 영상](../assets/clip.gif)](../assets/clip.mp4)

*빨간 영역이 휘어서 네 모서리가 각자 자기 편에 놓입니다.*

![추측은 앞으로 가고 잘못의 몫은 뒤로 돌아오는 학습 한 단계](../assets/diagram-train-step.png)

*추측은 앞으로 가고 잘못의 몫은 되돌아옵니다.*

![hidden layer가 있으면 직선 하나로 XOR을 나눈다](../assets/diagram-why-hidden.png)

*hidden layer가 없으면 직선 하나로는 4개 중 3개까지만 맞힙니다.*

![학습률 세 가지에서 단계에 따른 loss](../assets/fig-learning-rate.png)

*너무 작으면 느리고 너무 크면 loss가 치솟습니다.*

<details><summary>The math (optional)</summary>

sigmoid 출력과 cross-entropy loss에서 출력층의 잘못의 몫은 `(out - y) / n`입니다. hidden층의 몫은 그 값에 출력 weight를 곱하고 tanh 기울기 `1 - h²`를 곱한 것입니다. 테스트는 모든 기울기를 `(L(w+ε) - L(w-ε)) / 2ε`와 비교해 1e-6 안에서 맞는지 확인합니다.

학습 전 네트워크의 loss는 동전 던지기에 가까운 `ln 2 = 0.693` 근처입니다. 여기서는 0.671에서 시작합니다. learning rate 0.5로 3000 step을 돌리면 0.0016까지 내려가고 4개 중 4개를 맞힙니다. rate 60은 loss를 시작점보다 높입니다.

</details>

## 만들기

순전파, chain rule을 쓰는 역전파, 내리막으로 한 걸음 가는 순서입니다.

```python
def forward(p, X):
    h = np.tanh(X @ p["W1"] + p["b1"])
    return h, sigmoid(h @ p["W2"] + p["b2"])

def grads(p, X, Y):
    h, out = forward(p, X)
    d2 = (out - Y) / len(X)
    d1 = (d2 @ p["W2"].T) * (1 - h ** 2)
    return {"W2": h.T @ d2, "b2": d2.sum(0), "W1": X.T @ d1, "b1": d1.sum(0)}
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/06-deep-learning/01-a-neural-network-from-scratch -q
python3 phases/06-deep-learning/01-a-neural-network-from-scratch/code/main.py
```

## 실제 도구로 보기

PyTorch는 `loss.backward()`로 어떤 네트워크의 `grads`든 계산해 줍니다. 같은 weight에서 PyTorch의 기울기와 우리 것을 비교해 보세요.

Sources: [PyTorch build the model](https://docs.pytorch.org/tutorials/beginner/basics/buildmodel_tutorial.html),
[Neural Networks and Deep Learning](http://neuralnetworksanddeeplearning.com/).

## 결과물

`outputs/skill-gradient-check.md`는 학습을 돌리기 전에 손으로 쓴 역전파를 finite difference와 비교해 확인합니다.

## 연습 문제

1. `hidden=1`로 학습시키고 정확도가 어떻게 되는지 말하세요.
2. learning rate 0.01, 0.5, 5를 시험해 어느 쪽이 먼저 0.1 아래로 내려가는지 보세요.
3. `forward`의 `tanh`를 `sigmoid`로 바꾸고 `grads`도 맞게 고치세요.
