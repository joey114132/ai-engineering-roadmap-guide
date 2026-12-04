# Diffusion from Noise

> See how a model that only removes a little noise at a time can still create something new.

**Type:** Build   **Prerequisites:** probability, normal distribution   **Time:** ~20 minutes

![Cover illustration for Diffusion from Noise](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

Imagine a photo slowly dissolving into TV static, one tiny step at a time. A diffusion model learns to play that film backward.

You start from pure static and clean it a little each step. After many small steps a new picture appears, because every cleaning step nudges the static toward things the model has seen.

## Key Terms

- **Noise schedule**: the list of how much random noise is added at each step.
- **Forward process**: adding noise by the schedule until almost nothing of the original is left.
- **Denoiser**: a model that guesses which part of a noisy input is noise.
- **Reverse process**: starting from pure noise and removing a little of it at every step with the denoiser, which creates a new sample.

## The Problem

Making a picture in one shot is hard, because the model must get every detail right at once. Is there an easier way to turn nothing into something?

## The Concept

Training adds noise to real data and asks the denoiser to find it. Creating runs the film backward.

[![Dots at two values blur into noise, then gather back into two groups](../assets/clip.gif)](../assets/clip.mp4)

*The same dots are blurred by sixty noise steps, then cleaned by sixty denoising steps back onto the two data points.*

![Add noise to train, remove noise to create](../assets/diagram-noise-chain.png)

*Six stages: real data, noisy data, pure noise, a noise guess, a small cleaning, and a new sample.*

![One jump to any noise level](../assets/diagram-noise-jump.png)

*One formula jumps straight to any step, so training never walks every step.*

![Signal fades while noise grows, and samples land on two points](../assets/fig-signal-and-samples.png)

*After sixty steps almost no signal is left, and sixty cleaning steps put the samples back on the two data points.*

<details><summary>The math (optional)</summary>

With `alpha_bar` the running product of `1 - beta`, one jump gives `x_t = sqrt(alpha_bar) * x0 + sqrt(1 - alpha_bar) * eps`. At step 30 the signal weight is 0.56 and the noise weight is 0.83.

If `eps` is known, `x0 = (x_t - sqrt(1 - alpha_bar) * eps) / sqrt(alpha_bar)`, so training teaches the denoiser to guess `eps`. After 60 steps the signal weight is only 0.09.

Here the guess is exact because the data has just two points. A real model learns it with a neural network.

</details>

## Build It

The jump formula and one reverse step are each a line of numpy.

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

`reverse_step` removes one step of noise using the noise guess, then adds a little fresh randomness.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/09-generative-ai/02-diffusion-from-noise -q
python3 phases/09-generative-ai/02-diffusion-from-noise/code/main.py
```

## Use It

The Diffusers library packages the same loop as pipelines with a scheduler. Read its schedulers page and match `beta` and `alpha_bar` to this lesson.

![Six frames of one real denoising run, from colored static to a mountain lake](../assets/real-denoise.jpg)

*A real Z-Image Turbo run after steps 1, 2, 3, 4, 6 and 8 of 8 (AI-generated).*

Sources: [Denoising Diffusion Probabilistic Models](https://arxiv.org/abs/2006.11239),
[Diffusers schedulers](https://huggingface.co/docs/diffusers/api/schedulers/overview),
[Z-Image Turbo](https://huggingface.co/Comfy-Org/z_image_turbo).

## Ship It

`outputs/skill-diffusion-check.md` helps you explain and sanity-check a diffusion setup.

## Exercises

1. Change `BETAS` to end at 0.3 and find the step where the signal weight drops below 0.5.
2. Run `sample` with `T` cut to 10 steps and describe the samples.
3. Add a third data point at zero and check where the samples land.
