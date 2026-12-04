# Sound, Video and Mixed Inputs

> See how sound, video and text all become rows of number pieces that one model can read.

**Type:** Build   **Prerequisites:** arrays, the idea of a token   **Time:** ~20 minutes

![Cover illustration for Sound, Video and Mixed Inputs](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A model cannot hear or see. It reads rows of numbers. So every kind of input is first chopped into small pieces and lined up.

Sound becomes a picture of pitch over time, and a picture or a film becomes a grid of small tiles. Once everything is a row of pieces, one model can read words, pictures and sounds together.

## Key Terms

- **Spectrogram**: a picture of how strong each pitch is in each short slice of a sound.
- **Patch**: a small square tile cut from an image, flattened into one row of numbers.
- **Multimodal model**: one model that reads several kinds of input, such as text, sound and images, as one row of tokens.

## The Problem

A voice recording is thousands of numbers every second, and a film adds a whole picture every frame. How can a model that reads tokens take this in without drowning?

## The Concept

Cut each input into pieces, count the pieces, and watch the cost, because every piece looks at every other piece.

[![A spectrogram grows column by column as a window slides over a changing tone](../assets/clip.gif)](../assets/clip.mp4)

*A short window slides over the wave, and each slice adds one column showing which pitch is loudest.*

![Text, sound and image pieces join into one sequence for one model](../assets/diagram-one-sequence.png)

*Each kind of input becomes tokens, and the model sees one row.*

![Counting video tokens by sharing time](../assets/diagram-video-tokens.png)

*Letting a patch span two frames halves the tokens.*

![Spectrogram of a tone that changes pitch, and relative video cost](../assets/fig-spectrogram-and-tokens.png)

*The spectrogram shows the pitch jump, and sharing time cuts tokens to half and attention pairs to a quarter.*

<details><summary>The math (optional)</summary>

At 8,000 samples per second, a window of 256 and a hop of 128 give 1 + floor((8,000 - 256) / 128) = 61 slices per second. A 440 Hz tone peaks near bin 14, which is 437.5 Hz, because bins are 31.25 Hz apart.

A 64 by 64 image with 16 by 16 patches has 16 patches. A video of 16 frames then has 256 tokens, or 128 if each patch spans 2 frames.

Attention compares every token with every token, so the pairs are the length squared: 128 tokens give 16,384 pairs and 256 give 65,536. Twelve text tokens plus two images of 16 patches make 44 tokens and 1,936 pairs.

</details>

## Build It

`patchify` cuts an image into tiles and `spectrogram` slides a window over a wave.

```python
def patchify(img, p):
    h, w, c = img.shape
    return img.reshape(h // p, p, w // p, p, c).transpose(0, 2, 1, 3, 4).reshape(-1, p * p * c)

def spectrogram(wave):
    window = np.hanning(WIN)
    n = 1 + (len(wave) - WIN) // HOP
    return np.array([np.abs(np.fft.rfft(window * wave[i * HOP:i * HOP + WIN])) for i in range(n)])
```

`unpatchify` puts the tiles back, so nothing is lost.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/09-generative-ai/03-sound-video-and-mixed-inputs -q
python3 phases/09-generative-ai/03-sound-video-and-mixed-inputs/code/main.py
```

## Use It

Real tools do the same cutting, with feature extractors for audio and processors for images. Compare their output shapes with `spectrogram` and `patchify`.

[![A toy robot taps a colorful xylophone with two mallets](../assets/h3-clip.gif)](../assets/h3-clip.mp4)

*Generated with MiniMax H3 from one picture and one text prompt, sound included.*

Sources: [Vision Transformer](https://arxiv.org/abs/2010.11929),
[CLIP](https://arxiv.org/abs/2103.00020),
[Transformers feature extractors](https://huggingface.co/docs/transformers/main_classes/feature_extractor),
[MiniMax H3](https://huggingface.co/Comfy-Org/MiniMax-H3).

## Ship It

`outputs/skill-token-budget-for-media.md` estimates how many tokens a clip, image or recording costs.

## Exercises

1. Change `HOP` to 64 and predict the number of slices per second before running.
2. Find a patch size that makes a 64 by 64 image 64 tokens.
3. Add a second video to the mixed sequence and count the pairs.
