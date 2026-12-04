# Stage 09: Generative AI

This stage widens the picture from text to images, audio and video. You learn how text is sampled, how diffusion models turn noise into pictures, and how multimodal models connect words with pixels. It builds on the language models of stage 08, and stage 10 puts them to work on your own documents.

**Before you start:** Stage 08 (how LLMs generate tokens), basic PyTorch, and ideally a machine with a GPU for the image, audio and video exercises. Without a GPU, use smaller models and be patient.
**Rough effort:** 3 to 5 weeks of part-time study (rough estimate).

## Text generation

**What it is.** Text generation turns a model's next-token probabilities into actual text. Greedy decoding always takes the most likely token and tends to loop. Sampling draws from the distribution, and filters such as top-k (keep the k best tokens) and top-p (keep the smallest set whose probability adds up to p) cut off the unlikely tail.
**Why it matters.** These settings are the main dials you have over quality, variety and repetition without retraining anything.
**Do this.** Implement top-k and top-p filtering on a toy distribution and watch which tokens survive. Then find the same settings in the Transformers `generate` function.

```python
import numpy as np

def top_k(p, k):
    out = np.zeros_like(p)
    idx = np.argsort(-p)[:k]
    out[idx] = p[idx]
    return out / out.sum()

def top_p(p, threshold):
    order = np.argsort(-p)
    cum = np.cumsum(p[order])
    keep = order[: np.searchsorted(cum, threshold) + 1]
    out = np.zeros_like(p)
    out[keep] = p[keep]
    return out / out.sum()

p = np.array([0.5, 0.2, 0.1, 0.08, 0.06, 0.04, 0.02])
print("top-k 3 :", top_k(p, 3).round(2))
print("top-p .85:", top_p(p, 0.85).round(2))
# In Transformers: model.generate(**inputs, do_sample=True, top_p=0.9, temperature=0.8)
```

**Tick it when** you can predict how many tokens survive for a new threshold before running it, and name the `generate` argument that matches each filter.
**Read:** [Transformers: text generation strategies](https://huggingface.co/docs/transformers/generation_strategies) and [The Curious Case of Neural Text Degeneration](https://arxiv.org/abs/1904.09751).

## Image generation

**What it is.** Image generation models create a picture from a text prompt. Most current open systems are latent diffusion models: they work in a compressed image space, remove noise step by step, and use a text encoder to steer each step. The guidance scale sets how strongly the image should follow the prompt.
**Why it matters.** Knowing the dials (steps, guidance, seed) lets you get repeatable, controllable output instead of rerolling until something looks right.
**Do this.** Generate the same prompt with a fixed seed at three step counts and two guidance values, and compare the grid. This needs a GPU, or a lot of patience on CPU.

```python
import torch
from diffusers import DiffusionPipeline

pipe = DiffusionPipeline.from_pretrained(
    "stable-diffusion-v1-5/stable-diffusion-v1-5", torch_dtype=torch.float16).to("cuda")
prompt = "a small yellow robot reading a book, watercolor"
for steps in (10, 25, 50):
    g = torch.Generator("cuda").manual_seed(0)
    img = pipe(prompt, num_inference_steps=steps, guidance_scale=7.5, generator=g).images[0]
    img.save(f"robot_{steps}.png")
```

**Tick it when** you have three saved images from one seed, and you can describe in one sentence what more steps changed.
**Read:** [Hugging Face Diffusers docs](https://huggingface.co/docs/diffusers/index) and [High-Resolution Image Synthesis with Latent Diffusion Models](https://arxiv.org/abs/2112.10752).

## Audio generation

**What it is.** Audio generation covers speech synthesis (text to speech) and music or sound generation. Audio is a long list of samples, for example tens of thousands of numbers per second, so most models first compress it into a short sequence of discrete codes with an audio codec. A language model or a diffusion model then generates those codes.
**Why it matters.** Voice interfaces and music tools depend on it, and it follows the same patterns as text and images, so it is a good test of your understanding.
**Do this.** Generate a short clip with a small text-to-music model, then compute its length from the array shape and the sampling rate.

```python
import scipy.io.wavfile
from transformers import pipeline

synth = pipeline("text-to-audio", model="facebook/musicgen-small")
music = synth("calm piano melody with soft rain", forward_params={"do_sample": True})
audio, rate = music["audio"], music["sampling_rate"]
print(audio.shape, rate, "Hz")
scipy.io.wavfile.write("clip.wav", rate=rate, data=audio)
```

**Tick it when** you can play `clip.wav` and compute its duration in seconds from the printed shape and rate.
**Read:** [Transformers: MusicGen](https://huggingface.co/docs/transformers/model_doc/musicgen) and [Simple and Controllable Music Generation](https://arxiv.org/abs/2306.05284).

## Video generation

**What it is.** A video is a stack of images over time, so a video model must keep objects and motion consistent across frames. Current open models extend latent diffusion with a third axis, time, and compress the video in both space and time before denoising. Cost grows quickly with resolution and the number of frames.
**Why it matters.** Video generation shows where compute limits bite hardest, and you will need to budget for it before promising anything.
**Do this.** Read the CogVideoX page in the Diffusers docs, then generate a short clip. If you have no GPU with enough memory, only read and write down the frame count, resolution and memory advice the page gives.

```python
import torch
from diffusers import CogVideoXPipeline
from diffusers.utils import export_to_video

pipe = CogVideoXPipeline.from_pretrained("THUDM/CogVideoX-2b", torch_dtype=torch.float16)
pipe.enable_model_cpu_offload()
frames = pipe("a robot arm stacking colored blocks on a table",
              num_inference_steps=30, num_frames=49).frames[0]
export_to_video(frames, "arm.mp4", fps=8)
```

**Tick it when** you have either a short video file or a written list of the pipeline's frame count, step count and memory settings, and you can explain why more frames cost more than linearly in time or memory.
**Read:** [Video Diffusion Models](https://arxiv.org/abs/2204.03458) and [Diffusers: CogVideoX](https://huggingface.co/docs/diffusers/api/pipelines/cogvideox).

## Diffusion models

**What it is.** A diffusion model is trained by taking real data, adding noise in many small steps until it is pure noise, and teaching a network to predict the noise that was added. Generation runs this backwards, starting from random noise. The forward step has a closed form, so you can jump straight to any noise level.
**Why it matters.** Diffusion is the idea behind most image, audio and video generators, and its vocabulary (timestep, schedule, noise prediction) shows up in every library.
**Do this.** Implement the forward noising formula in NumPy, watch the signal fade as the timestep grows, and check that you can recover the original from the true noise.

```python
import numpy as np

rng = np.random.default_rng(0)
T = 1000
betas = np.linspace(1e-4, 0.02, T)
abar = np.cumprod(1 - betas)                 # cumulative signal kept at each step
x0 = np.sin(np.linspace(0, 4 * np.pi, 512))  # a toy signal

for t in (0, 100, 500, 999):
    eps = rng.normal(size=x0.shape)
    xt = np.sqrt(abar[t]) * x0 + np.sqrt(1 - abar[t]) * eps
    print(t, round(float(abar[t]), 4), "corr with x0:", round(float(np.corrcoef(x0, xt)[0, 1]), 3))

x0_hat = (xt - np.sqrt(1 - abar[t]) * eps) / np.sqrt(abar[t])
print("recovered exactly:", np.allclose(x0_hat, x0))
```

**Tick it when** correlation falls toward 0 as `t` grows, the recovery line prints `True`, and you can explain what the network must predict to make that recovery possible.
**Read:** [Denoising Diffusion Probabilistic Models](https://arxiv.org/abs/2006.11239) and [Diffusers: write your own pipeline](https://huggingface.co/docs/diffusers/using-diffusers/write_own_pipeline).

## Multimodal AI

**What it is.** Multimodal models handle more than one kind of data, such as text, images and audio, in one system. CLIP is the classic example: it trains an image encoder and a text encoder so that a picture and its caption land close together in one shared space. That makes zero-shot classification possible, because you just compare the image with text labels.
**Why it matters.** Shared embedding spaces connect modalities, and the same trick drives image search and the vision parts of larger models.
**Do this.** Run zero-shot classification with CLIP on a plain red image and three text labels. This confirms the model compares pixels with text.

```python
from PIL import Image
from transformers import CLIPModel, CLIPProcessor

name = "openai/clip-vit-base-patch32"
model, proc = CLIPModel.from_pretrained(name), CLIPProcessor.from_pretrained(name)
img = Image.new("RGB", (224, 224), "red")
labels = ["a red square", "a blue square", "a photo of a dog"]
inputs = proc(text=labels, images=img, return_tensors="pt", padding=True)
probs = model(**inputs).logits_per_image.softmax(dim=1)[0]
for label, p in zip(labels, probs.tolist()):
    print(label, round(p, 3))
```

**Tick it when** "a red square" gets the highest probability, and you can explain what the softmax is normalizing over.
**Read:** [Learning Transferable Visual Models From Natural Language Supervision (CLIP)](https://arxiv.org/abs/2103.00020) and [Flamingo: a Visual Language Model for Few-Shot Learning](https://arxiv.org/abs/2204.14198).

## Vision-language models

**What it is.** A vision-language model (VLM) takes images and text as input and writes text as output. A typical design passes the image through a vision encoder, maps the result into the language model's embedding space, and lets the language model answer as if the image were extra tokens. That lets you ask questions about pictures, charts and screenshots.
**Why it matters.** VLMs read documents, UI screenshots and camera frames, which makes them useful in robotics and in any pipeline that starts from images.
**Do this.** Ask a small VLM to describe an image and then ask a question whose answer is in the picture. Use the chat-message format from the Transformers task page.

```python
from transformers import pipeline

pipe = pipeline("image-text-to-text", model="llava-hf/llava-interleave-qwen-0.5b-hf")
url = "https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/pipeline-cat-chonk.jpeg"
messages = [{"role": "user", "content": [
    {"type": "image", "image": url},
    {"type": "text", "text": "Describe this image."}]}]
out = pipe(text=messages, max_new_tokens=40, return_full_text=False)
print(out[0]["generated_text"])
```

**Tick it when** the description matches what you see in the image, and you have found one question the model answers wrongly.
**Read:** [Visual Instruction Tuning (LLaVA)](https://arxiv.org/abs/2304.08485) and [Transformers: image-text-to-text](https://huggingface.co/docs/transformers/tasks/image_text_to_text).

## Stage project

Build a "prompt to checked image" tool that generates, describes and scores its own output. One to two days, with a GPU or a patient CPU.

1. Take a text prompt and generate an image with a diffusion pipeline using a fixed seed. Save the seed and settings next to the image.
2. Describe the image with a vision-language model.
3. Compute a CLIP score between the original prompt and the image, and between the prompt and a deliberately wrong prompt.
4. Wrap the three steps in one script that writes a small report with the image, the caption, the two scores and the settings.

**Done when** you can run the script on five prompts and see that the right prompt scores higher than the wrong one in at least four cases, with the images and captions saved for a quick look.
