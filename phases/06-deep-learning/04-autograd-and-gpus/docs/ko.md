# Autograd와 GPU (Autograd and GPUs)

> 모든 gradient를 대신 찾아 주는 기계를 만들고 GPU가 그 계산에 잘 맞는 이유를 봅니다.

**유형:** 만들기   **선수 지식:** 처음부터 만드는 신경망   **시간:** 약 15분

![Autograd와 GPU (Autograd and GPUs) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

학습에는 모든 weight에 대한 loss의 기울기가 필요해요. 요리하면서 단계마다 적어 둔다고 생각해 보세요. 적어 둔 목록을 거꾸로 읽으면 어떤 재료가 맛을 바꿨는지 알 수 있어요. autograd가 들고 있는 것이 바로 그 기록이에요.

그러면 GPU는 그 기록에 있는 서로 독립인 곱셈 여러 개를 한꺼번에 돌려요. 요리사 수천 명이 있는 주방과 같아요.

## 핵심 용어

- **Gradient**: 입력 하나를 조금 움직였을 때 출력이 얼마나 변하는지입니다.
- **Autograd**: 모든 연산을 기록한 다음 그 기록을 거꾸로 따라가며 모든 gradient를 구하는 코드입니다.
- **Computation graph**: 기록된 단계로 숫자마다 노드가 있고 입력에서 결과로 화살표가 이어집니다.
- **Tensor**: framework가 장치 사이로 옮기는 n차원 숫자 배열입니다.
- **GPU**: 작은 연산 줄이 수천 개 있어서 단순한 연산을 여럿 함께 하도록 만든 칩입니다.

## 문제

새 모델마다 역전파를 손으로 쓰면 느리고 틀리기 쉽습니다. 모델은 또 엄청나게 많은 곱셈을 돌립니다. framework는 어떻게 모든 gradient를 얻으면서도 빠르게 돌 수 있을까요?

## 개념

PyTorch와 TensorFlow는 그래프를 기록하고 거꾸로 따라가며 서로 독립인 곱셈을 GPU에 넘깁니다.

[![값이 그래프를 따라 앞으로 흐른 뒤 gradient가 거꾸로 흐르는 영상](../assets/clip.gif)](../assets/clip.mp4)

*파란 값이 앞으로 가고 이어서 주황 gradient가 되돌아옵니다.*

![autograd는 앞으로 계산한 뒤 거꾸로 따라간다](../assets/diagram-autograd.gif)

*framework가 역전파를 대신 써 줍니다.*

![행렬 곱이 서로 독립인 내적들로 나뉜다](../assets/diagram-gpu-parallel.gif)

*내적 하나하나를 각자의 줄에서 돌릴 수 있습니다.*

![크기에 따른 반복문 행렬 곱과 벡터화 행렬 곱의 시간](../assets/fig-loop-vs-vector.gif)

*벡터화된 한 번의 호출이 모든 크기에서 파이썬 반복문보다 빠릅니다.*

<details><summary>The math (optional)</summary>

뉴런은 w = 0.8, x = 2, b = -1일 때 `out = tanh(w·x + b)`이고 `out = 0.537`입니다. tanh의 기울기는 `1 - out²`로 0.712입니다. 그러면 `dw = 0.712 × x = 1.42`이고 `dx = 0.712 × w = 0.57`이며 `db = 0.71`입니다. 값이 두 번 쓰이면 두 경로가 더해져서 x = 3에서 `x·x`의 기울기는 6입니다.

64 by 64 행렬 곱은 서로 독립인 내적 4096개이고 연산은 `2 × 64³ = 524288`번입니다. 테스트는 각 gradient를 finite difference와 비교합니다.

</details>

## 만들기

연산마다 자기 gradient를 입력에 돌려보내는 작은 함수를 저장합니다.

```python
def __mul__(self, o):
    o = o if isinstance(o, Value) else Value(o)
    out = Value(self.data * o.data, (self, o))
    def back():  # d(ab)/da = b and d(ab)/db = a
        self.grad += o.data * out.grad
        o.grad += self.data * out.grad
    out._back = back
    return out
```

`backward()`는 `graph(out)`을 거꾸로 돌면서 각 `_back`을 부릅니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/06-deep-learning/04-autograd-and-gpus -q
python3 phases/06-deep-learning/04-autograd-and-gpus/code/main.py
```

## 실제 도구로 보기

PyTorch는 `loss.backward()`로 TensorFlow는 `tf.GradientTape`로 같은 일을 합니다. 둘 다 GPU가 있으면 GPU에서 돕니다. 같은 숫자로 PyTorch와 `neuron`을 비교해 보세요.

Sources: [PyTorch CUDA notes](https://docs.pytorch.org/docs/stable/notes/cuda.html),
[TensorFlow quickstart](https://www.tensorflow.org/tutorials/quickstart/beginner).

## 결과물

`outputs/skill-autograd-debug.md`는 framework의 gradient를 finite difference와 비교하고 끊어진 그래프를 찾아 줍니다.

## 연습 문제

1. `__pow__` 메서드를 추가하고 gradient를 finite difference로 확인하세요.
2. 0으로 되돌리지 않고 `backward()`를 두 번 부르고 gradient가 커지는 이유를 말하세요.
3. n = 128에서 `matmul_loop`의 시간을 재고 `A @ B`와의 비율을 예측하세요.
