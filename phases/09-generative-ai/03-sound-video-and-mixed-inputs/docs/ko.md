# 소리와 영상과 섞인 입력 (Sound, Video and Mixed Inputs)

> 소리와 영상과 글이 모두 모델 하나가 읽을 수 있는 숫자 조각의 줄이 되는 모습을 봅니다.

**유형:** 만들기   **선수 지식:** 배열, token이라는 개념   **시간:** 약 20분

![소리와 영상과 섞인 입력 (Sound, Video and Mixed Inputs) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

모델은 듣지도 보지도 못해요. 숫자의 줄을 읽을 뿐이에요. 그래서 어떤 입력이든 먼저 작은 조각으로 잘라 한 줄로 세워요.

소리는 시간에 따른 음높이 그림이 되고 사진이나 영화는 작은 타일의 격자가 돼요. 모든 것이 조각의 줄이 되면 모델 하나가 글과 그림과 소리를 함께 읽을 수 있어요.

## 핵심 용어

- **Spectrogram**: 소리를 짧게 자른 조각마다 음높이별 세기가 얼마인지 보여 주는 그림입니다.
- **Patch**: 이미지에서 잘라 낸 작은 네모 타일을 숫자 한 줄로 펼친 것입니다.
- **Multimodal model**: 글과 소리와 이미지처럼 여러 종류의 입력을 token 한 줄로 읽는 모델 하나입니다.

## 문제

목소리 녹음은 1초에 숫자가 수천 개이고 영화는 프레임마다 그림 한 장이 더해집니다. token을 읽는 모델이 어떻게 이것을 빠지지 않고 받아들일 수 있을까요?

## 개념

입력을 조각으로 자르고 조각 수를 세고 비용을 지켜봅니다. 조각마다 다른 모든 조각을 보기 때문입니다.

[![음이 바뀌는 소리 위로 창이 미끄러지며 스펙트로그램이 한 열씩 자라는 영상](../assets/clip.gif)](../assets/clip.mp4)

*짧은 창이 파형 위를 미끄러지고 조각마다 가장 센 음높이를 보여 주는 열이 하나씩 더해집니다.*

![글과 소리와 이미지 조각이 한 줄이 되어 모델 하나로 들어가는 그림](../assets/diagram-one-sequence.png)

*입력 종류마다 token이 되고 모델은 한 줄을 봅니다.*

![시간을 나눠 쓰는 영상 token 세기](../assets/diagram-video-tokens.png)

*patch 하나가 프레임 두 장에 걸치게 하면 token이 절반이 됩니다.*

![음높이가 바뀌는 소리의 스펙트로그램과 영상 비용 비교](../assets/fig-spectrogram-and-tokens.png)

*스펙트로그램은 음높이가 뛰는 모습을 보여 주고 시간을 나눠 쓰면 token은 절반 attention 쌍은 4분의 1이 됩니다.*

<details><summary>The math (optional)</summary>

초당 표본 8,000개와 창 256과 간격 128이면 초당 조각은 1 + floor((8,000 - 256) / 128) = 61개입니다.
440 Hz 소리는 bin 14 근처에서 봉우리를 만듭니다. 그 값은 437.5 Hz이고 bin 간격이 31.25 Hz이기 때문입니다.

64 곱하기 64 이미지를 16 곱하기 16 patch로 자르면 patch가 16개입니다.
프레임 16장짜리 영상은 token이 256개이고 patch가 프레임 2장에 걸치면 128개입니다.

attention은 모든 token을 서로 비교하므로 쌍의 수는 길이의 제곱입니다. 128개는 16,384쌍이고 256개는 65,536쌍입니다.
글 token 12개와 patch 16개짜리 이미지 2장을 합치면 token 44개에 1,936쌍입니다.

</details>

## 만들기

`patchify`는 이미지를 타일로 자르고 `spectrogram`은 파형 위로 창을 미끄러뜨립니다.

```python
def patchify(img, p):
    h, w, c = img.shape
    return img.reshape(h // p, p, w // p, p, c).transpose(0, 2, 1, 3, 4).reshape(-1, p * p * c)

def spectrogram(wave):
    window = np.hanning(WIN)
    n = 1 + (len(wave) - WIN) // HOP
    return np.array([np.abs(np.fft.rfft(window * wave[i * HOP:i * HOP + WIN])) for i in range(n)])
```

`unpatchify`가 타일을 다시 붙이므로 잃는 것은 없습니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/09-generative-ai/03-sound-video-and-mixed-inputs -q
python3 phases/09-generative-ai/03-sound-video-and-mixed-inputs/code/main.py
```

## 실제 도구로 보기

실제 도구도 같은 조각내기를 합니다. 소리에는 feature extractor를 이미지에는 processor를 씁니다. 출력 모양을 `spectrogram`과 `patchify`와 비교해 보세요.

[![장난감 로봇이 채 두 개로 알록달록한 실로폰을 친다](../assets/h3-clip.gif)](../assets/h3-clip.mp4)

*Generated with MiniMax H3. 그림 한 장과 글 한 줄로 소리까지 만든 클립입니다.*

Sources: [Vision Transformer](https://arxiv.org/abs/2010.11929),
[CLIP](https://arxiv.org/abs/2103.00020),
[Transformers feature extractors](https://huggingface.co/docs/transformers/main_classes/feature_extractor),
[MiniMax H3](https://huggingface.co/Comfy-Org/MiniMax-H3).

## 결과물

`outputs/skill-token-budget-for-media.md`는 영상 클립이나 이미지나 녹음이 token을 몇 개 쓰는지 어림해 줍니다.

## 연습 문제

1. `HOP`을 64로 바꾸고 실행하기 전에 초당 조각 수를 예측하세요.
2. 64 곱하기 64 이미지가 token 64개가 되는 patch 크기를 찾으세요.
3. 섞인 줄에 영상을 하나 더 넣고 쌍의 수를 세어 보세요.
