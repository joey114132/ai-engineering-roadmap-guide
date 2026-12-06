# 합성곱 (Convolutions)

> 작은 스텐실 하나가 그림 위를 밀리며 가장자리를 찾아내는 모습을 봅니다.

**유형:** 만들기   **선수 지식:** 벡터와 행렬, 처음부터 만드는 신경망   **시간:** 약 15분

![합성곱 (Convolutions) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

convolution은 작은 창을 그림 위로 밀면서 모든 자리에 점수를 매기는 방법이에요. 사진 위 곳곳에 스텐실을 대 보고 그림이 스텐실과 얼마나 닮았는지 묻는다고 생각해 보세요.

같은 스텐실을 어디서나 쓰기 때문에 무늬가 어디에 있든 찾아낼 수 있어요. 학습된 스텐실은 먼저 가장자리를 찾고 뒤쪽 층이 가장자리를 모아 모양을 만들어요.

## 핵심 용어

- **Kernel**: 이미지 위를 밀리는 작은 weight 격자입니다. 모델이 배우는 것이 이 숫자들입니다.
- **Feature map**: kernel이 창 위치마다 낸 점수를 모아 놓은 격자입니다.
- **Stride**: 창이 점수 하나를 내고 나서 몇 픽셀 움직이는지입니다.
- **Padding**: 창이 가장자리에도 중심을 둘 수 있게 덧붙이는 테두리 픽셀입니다.
- **Pooling**: 작은 블록마다 가장 센 점수만 남겨서 지도를 줄이는 방법입니다.

## 문제

8 by 8 이미지를 같은 크기의 지도로 바꾸는 plain layer에는 weight가 2304개 필요합니다. 물체가 한 픽셀만 움직여도 새로운 입력처럼 보입니다. 모델이 가장자리를 한 번 배워서 어디서나 찾으려면 어떻게 해야 할까요?

## 개념

이미지 모델은 작은 kernel 하나를 어디서나 다시 쓰기 때문에 weight가 훨씬 적게 들고 무늬가 어디에 나타나든 알아봅니다.

[![kernel이 이미지 위를 밀리며 feature map을 채우는 영상](../assets/clip.gif)](../assets/clip.mp4)

*파란 창이 밀리면서 점수가 한 칸씩 채워집니다.*

![창과 kernel을 곱하면 숫자 하나가 나온다](../assets/diagram-slide.gif)

*창에 kernel을 곱해서 더합니다.*

![작은 CNN은 convolution과 pooling과 분류기를 쌓는다](../assets/diagram-cnn-stack.gif)

*공유하는 weight 9개가 수천 개를 대신합니다.*

![이미지와 가장자리 지도와 pooling 지도를 나란히 놓은 그림](../assets/fig-feature-maps.gif)

*왼쪽 가장자리는 양수이고 오른쪽 가장자리는 음수입니다.*

<details><summary>The math (optional)</summary>

출력 크기는 이미지 크기 `n`, kernel 크기 `k`, padding `p`, stride `s`에 대해 `(n + 2p - k) / s + 1`입니다. `n = 8`이고 `k = 3`이면 6이고 padding 1이면 8이며 stride 2이면 3입니다.

kernel은 모든 행이 `[-1, 0, 1]`입니다. 오른쪽 픽셀에서 왼쪽 픽셀을 뺍니다. 밝은 정사각형에서 왼쪽 가장자리는 3점이고 안쪽은 0점이며 오른쪽 가장자리는 -3점입니다.

같은 6 by 6 지도를 만드는 dense layer는 64 곱하기 36인 2304개의 weight가 필요합니다. 테스트는 예시에서 gradient descent로 kernel을 다시 배워 냅니다.

</details>

## 만들기

모든 창을 모은 다음 행렬 곱 한 번으로 점수를 다 냅니다.

```python
def patches(img, k, stride=1, pad=0):
    img = np.pad(img, pad)
    rows, cols = out_size(img.shape[0], k, stride), out_size(img.shape[1], k, stride)
    return np.array([img[i*stride:i*stride+k, j*stride:j*stride+k].ravel()
                     for i in range(rows) for j in range(cols)])

def conv2d(img, kern, stride=1, pad=0):
    n = out_size(img.shape[0], kern.shape[0], stride, pad)
    return (patches(img, kern.shape[0], stride, pad) @ kern.ravel()).reshape(n, -1)
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/06-deep-learning/02-convolutions -q
python3 phases/06-deep-learning/02-convolutions/code/main.py
```

## 실제 도구로 보기

PyTorch의 `torch.nn.Conv2d`는 같은 kernel, stride, padding을 씁니다. 같은 kernel을 넣고 출력을 `conv2d`와 비교해 보세요.

Sources: [d2l convolutional networks](https://d2l.ai/chapter_convolutional-neural-networks/index.html),
[PyTorch tutorials](https://docs.pytorch.org/tutorials/beginner/basics/intro.html).

## 결과물

`outputs/skill-conv-shape-check.md`는 conv layer의 출력 크기와 줄어드는 weight 수를 계산합니다.

## 연습 문제

1. `V.T`를 kernel로 쓰고 어떤 가장자리가 밝아지는지 말하세요.
2. `stride=2`와 `pad=1`을 써 보고 출력 shape을 먼저 예측하세요.
3. `IMG`를 두 열 옮기고 두 가장자리 지도를 비교하세요.
