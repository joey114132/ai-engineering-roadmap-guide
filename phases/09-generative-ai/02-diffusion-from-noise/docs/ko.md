# 노이즈에서 시작하는 디퓨전 (Diffusion from Noise)

> 한 번에 노이즈를 조금만 지우는 모델이 어떻게 새로운 것을 만들어 내는지 봅니다.

**유형:** 만들기   **선수 지식:** 확률, 정규분포   **시간:** 약 20분

![노이즈에서 시작하는 디퓨전 (Diffusion from Noise) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

사진이 TV 지직거림으로 아주 조금씩 녹아 사라지는 장면을 떠올려 보세요. 디퓨전 모델은 그 필름을 거꾸로 돌리는 법을 배워요.

순수한 지직거림에서 시작해 한 단계마다 조금씩 닦아요. 작은 단계를 많이 거치면 새 그림이 나타나요. 닦을 때마다 모델이 본 적 있는 모양 쪽으로 지직거림이 살짝 밀리기 때문이에요.

## 핵심 용어

- **Noise schedule**: 단계마다 무작위 노이즈를 얼마나 더할지 적은 목록입니다.
- **Forward process**: schedule에 따라 노이즈를 더해서 원본이 거의 남지 않을 때까지 가는 과정입니다.
- **Denoiser**: 노이즈가 섞인 입력에서 어느 부분이 노이즈인지 짐작하는 모델입니다.
- **Reverse process**: 순수한 노이즈에서 시작해 단계마다 denoiser로 조금씩 노이즈를 지워 새 sample을 만드는 과정입니다.

## 문제

그림을 한 번에 만들기는 어렵습니다. 모델이 모든 세부를 한꺼번에 맞춰야 하기 때문입니다. 아무것도 없는 곳에서 무언가를 만드는 더 쉬운 방법은 없을까요?

## 개념

학습은 진짜 데이터에 노이즈를 더하고 denoiser에게 그 노이즈를 찾게 합니다. 만들 때는 필름을 거꾸로 돌립니다.

[![두 값에 있던 점이 노이즈로 번졌다가 다시 두 무리로 모이는 영상](../assets/clip.gif)](../assets/clip.mp4)

*같은 점들이 노이즈 60단계로 번진 뒤 지우기 60단계를 거쳐 두 데이터 점으로 돌아옵니다.*

![학습하려면 노이즈를 더하고 만들려면 노이즈를 지운다](../assets/diagram-noise-chain.gif)

*여섯 단계는 진짜 데이터, 노이즈가 낀 데이터, 순수한 노이즈, 노이즈 짐작, 조금 닦기, 새 sample입니다.*

![어떤 노이즈 수준이든 한 번에 건너뛰기](../assets/diagram-noise-jump.gif)

*공식 하나로 어느 단계든 바로 건너뛰므로 학습은 모든 단계를 걷지 않습니다.*

![신호는 줄고 노이즈는 늘며 sample은 두 점에 모인다](../assets/fig-signal-and-samples.gif)

*60단계 뒤에는 신호가 거의 없고 60번 닦으면 sample이 두 데이터 점으로 돌아옵니다.*

<details><summary>The math (optional)</summary>

`alpha_bar`를 `1 - beta`의 누적곱이라 하면 한 번의 건너뛰기는 `x_t = sqrt(alpha_bar) * x0 + sqrt(1 - alpha_bar) * eps`입니다.
30단계에서 신호 가중치는 0.56이고 노이즈 가중치는 0.83입니다.

`eps`를 알면 `x0 = (x_t - sqrt(1 - alpha_bar) * eps) / sqrt(alpha_bar)`이므로 학습은 denoiser가 `eps`를 짐작하게 가르칩니다.
60단계 뒤 신호 가중치는 0.09뿐입니다.

여기서는 데이터가 두 점뿐이라 짐작이 정확합니다. 실제 모델은 신경망으로 짐작을 배웁니다.

</details>

## 만들기

건너뛰기 공식과 뒤로 한 걸음은 각각 numpy 한 줄입니다.

```python
def q_sample(x0, t, eps):
    return np.sqrt(ALPHA_BARS[t]) * x0 + np.sqrt(1 - ALPHA_BARS[t]) * eps

def sample(n, seed=0):
    rng = np.random.default_rng(seed)
    x = rng.normal(size=n)
    for t in range(T - 1, -1, -1):
        x = reverse_step(x, t, rng)
    return x
```

`reverse_step`은 노이즈 짐작으로 한 단계만큼 지운 다음 새 무작위를 조금 더합니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/09-generative-ai/02-diffusion-from-noise -q
python3 phases/09-generative-ai/02-diffusion-from-noise/code/main.py
```

## 실제 도구로 보기

Diffusers 라이브러리는 같은 반복을 scheduler가 달린 pipeline으로 묶어 둡니다. scheduler 문서를 읽고 `beta`와 `alpha_bar`를 이 레슨과 맞춰 보세요.

![실제 잡음 제거 한 번을 여섯 장면으로 본 것. 색 잡음에서 산과 호수로 바뀐다](../assets/real-denoise.jpg)

*실제 Z-Image Turbo 실행을 8단계 중 1, 2, 3, 4, 6, 8단계 뒤에 본 그림입니다 (AI로 만든 그림).*

Sources: [Denoising Diffusion Probabilistic Models](https://arxiv.org/abs/2006.11239),
[Diffusers schedulers](https://huggingface.co/docs/diffusers/api/schedulers/overview),
[Z-Image Turbo](https://huggingface.co/Comfy-Org/z_image_turbo).

## 결과물

`outputs/skill-diffusion-check.md`는 디퓨전 설정을 설명하고 점검하도록 도와줍니다.

## 연습 문제

1. `BETAS`가 0.3에서 끝나도록 바꾸고 신호 가중치가 0.5 아래로 떨어지는 단계를 찾으세요.
2. `T`를 10단계로 줄여 `sample`을 돌리고 sample을 설명하세요.
3. 0에 세 번째 데이터 점을 더하고 sample이 어디에 모이는지 확인하세요.
