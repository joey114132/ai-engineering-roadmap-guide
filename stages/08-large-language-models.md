# Stage 08: Large language models

This stage covers what large language models (LLMs) are, how they are built, and how you control and shrink them. You move from the Transformer you built in stage 07 to the decoder-only models behind chat assistants, then learn prompting, context limits, tokenization costs, fine-tuning and quantization. The next stage uses these models to generate text, images, audio and video.

**Before you start:** Stage 07 (tokenization basics, attention, the Transformer block), and comfort with PyTorch or at least NumPy.
**Rough effort:** 4 to 6 weeks of part-time study (rough estimate).

## LLM fundamentals

**What it is.** A large language model is a neural network trained to predict the next token given the tokens before it. Pretraining on a huge text corpus teaches it grammar, facts and patterns, and later steps such as instruction tuning make it follow requests. At inference time it produces one token at a time, sampling from a probability distribution.
**Why it matters.** Almost every LLM behavior you will debug, from repetition to made-up facts, comes back to this loop of predicting and sampling.
**Do this.** Take four fake logits (the raw scores the model outputs) and see how temperature reshapes the distribution and the sampled tokens.

```python
import numpy as np

tokens = ["the", "a", "cat", "xyzzy"]
logits = np.array([2.0, 1.0, 0.5, -1.0])

def probs(l, temperature):
    e = np.exp((l - l.max()) / temperature)
    return e / e.sum()

rng = np.random.default_rng(0)
for T in (0.2, 1.0, 2.0):
    p = probs(logits, T)
    draws = rng.choice(tokens, size=1000, p=p)
    print(T, p.round(2), {t: int((draws == t).sum()) for t in tokens})
```

**Tick it when** you can explain, from your printed counts, why a low temperature makes output repetitive and a high one makes it erratic.
**Read:** [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) and [Scaling Laws for Neural Language Models](https://arxiv.org/abs/2001.08361).

## GPT architecture

**What it is.** GPT is a decoder-only Transformer: token and position embeddings, a stack of blocks with causal self-attention, a final layer norm, and an output layer that maps back to vocabulary scores. The output layer often shares its weights with the input embedding. GPT-2 small is the standard size for learning.
**Why it matters.** When you can count where the parameters live, you can estimate memory, speed and cost for any model of this family.
**Do this.** Compute the parameter count of GPT-2 small by hand from its config (12 layers, width 768, 12 heads, context 1024, vocabulary 50257). With the Transformers library installed, compare your number with the model itself.

```python
V, T, d, L = 50257, 1024, 768, 12
emb = V * d + T * d                       # token + position tables
attn = d * 3 * d + 3 * d + d * d + d      # qkv projection + output projection
mlp = d * 4 * d + 4 * d + 4 * d * d + d   # up and down projections
ln = 2 * 2 * d                            # two layer norms per block
total = emb + L * (attn + mlp + ln) + 2 * d   # plus the final layer norm
print(round(total / 1e6, 1), "million parameters")
# optional check, needs transformers and a download:
# from transformers import AutoModelForCausalLM
# m = AutoModelForCausalLM.from_pretrained("gpt2")
# print(sum(p.numel() for p in m.parameters()) / 1e6)
```

**Tick it when** your count prints about 124 million and you can say which part is the largest (the MLPs across all layers) and which single table is the biggest (the token embedding).
**Read:** [Language Models are Unsupervised Multitask Learners (GPT-2)](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) and the [GPT-2 page in the Transformers docs](https://huggingface.co/docs/transformers/model_doc/gpt2).

## Open-source LLMs

**What it is.** Open-source LLMs, more precisely open-weight models, are models whose trained weights you can download and run yourself. Their licenses differ a lot, from fully permissive to limited by use or company size. The Hugging Face Hub is where most of them are published, with a model card per repository.
**Why it matters.** Running a model yourself gives you privacy, predictable cost and the ability to fine-tune, and it is how you will test the tools in stages 10 to 12.
**Do this.** Run a small instruction-tuned model on your laptop with the Transformers library, then open its model card and write down its license and context length.

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

name = "Qwen/Qwen2.5-0.5B-Instruct"
tok = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name)
msgs = [{"role": "user", "content": "Explain gradient descent in two sentences."}]
text = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
inputs = tok(text, return_tensors="pt")
out = model.generate(**inputs, max_new_tokens=80)
print(tok.decode(out[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True))
```

**Tick it when** the model answers on your machine and you can state its license and whether that license allows commercial use.
**Read:** [Llama 2: Open Foundation and Fine-Tuned Chat Models](https://arxiv.org/abs/2307.09288) and the [Hugging Face model hub](https://huggingface.co/models).

## Prompt engineering

**What it is.** Prompt engineering is writing the input to a model so it reliably does what you want. Useful tools are clear instructions, examples in the prompt (few-shot), a stated output format, and asking for step-by-step reasoning on hard problems. It is closer to testing than to writing: you change the prompt, measure, and keep what works.
**Why it matters.** A tested prompt is the cheapest improvement you can make to an LLM feature, and it needs no training.
**Do this.** Build a tiny evaluation harness before you tune any prompt. The fake model below lets the loop run offline. Replace `call_model` with a real API or local model call.

```python
import re

CASES = [("Paris is the capital of France.", "France"),
         ("Tokyo is in Japan.", "Japan"),
         ("Rio de Janeiro is in Brazil.", "Brazil")]
PROMPTS = {
    "bare": "Which country is mentioned? Text: {text}",
    "strict": "Reply with the country name only, no other words.\nText: {text}",
}

def call_model(prompt):   # stand-in; swap for a real model call
    country = re.findall(r"France|Japan|Brazil", prompt)[0]
    return country if "only" in prompt else f"The country is {country}."

for name, template in PROMPTS.items():
    hits = sum(call_model(template.format(text=t)).strip() == want for t, want in CASES)
    print(name, f"{hits}/{len(CASES)}")
```

**Tick it when** the harness reports a different score for each prompt, and you have swapped in a real model and kept the better prompt.
**Read:** [Anthropic prompt engineering overview](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview) and [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903).

## Context windows

**What it is.** The context window is the maximum number of tokens a model can read and write in one request, counting the prompt and the reply together. Anything beyond it is cut or rejected. Even inside the window, models often use information in the middle of a long input less well than information at the start or end.
**Why it matters.** Chat history, retrieved documents and tool results all compete for this space, so you need a rule for what to drop.
**Do this.** Write the trimming function every chat app needs: keep the system message, then keep the newest messages that fit a token budget. The counter is passed in so you can swap in a real tokenizer.

```python
def fit(messages, budget, count):
    system, rest = messages[0], messages[1:]
    used = count(system["content"])
    kept = []
    for m in reversed(rest):
        n = count(m["content"])
        if used + n > budget:
            break
        kept.append(m)
        used += n
    return [system] + kept[::-1], used

msgs = [{"role": "system", "content": "You are terse."}] + [
    {"role": "user", "content": f"message number {i} " + "word " * 10} for i in range(20)]
kept, used = fit(msgs, budget=60, count=lambda s: len(s.split()))
print(len(kept), "kept,", used, "words used")
print(kept[1]["content"][:20])
```

**Tick it when** the system message is always kept, the newest message is always kept, and you can explain one case where simply dropping the oldest messages loses something important.
**Read:** [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172) and [Anthropic: context windows](https://docs.anthropic.com/en/docs/build-with-claude/context-windows).

## Tokenization

**What it is.** This is the LLM-specific side of tokenization. Stage 07 covered the basics: subword vocabularies built with byte pair encoding. Here the point is that each model family has its own vocabulary, so the same text gives different token counts on different models. Providers bill and enforce limits in tokens.
**Why it matters.** Token counts decide cost, speed and how much fits in the context window. Some languages and formats, such as Korean text, JSON and code, use many more tokens per character than plain English.
**Do this.** Count tokens for several kinds of text with the `tiktoken` library and compare characters per token. Treat the counts as an estimate for other providers, and use their own counting tools for exact numbers.

```python
import tiktoken

enc = tiktoken.get_encoding("cl100k_base")
samples = {
    "english": "The quick brown fox jumps over the lazy dog.",
    "korean": "빠른 갈색 여우가 게으른 개를 뛰어넘는다.",
    "json": '{"id": 12345, "name": "robot", "ok": true}',
    "code": "def add(a, b):\n    return a + b\n",
}
for name, s in samples.items():
    ids = enc.encode(s)
    assert enc.decode(ids) == s
    print(name, len(s), "chars", len(ids), "tokens", round(len(s) / len(ids), 2), "chars/token")
```

**Tick it when** you can say which sample is the most token-hungry and compute the cost of one million characters of it at a price you look up.
**Read:** [tiktoken](https://github.com/openai/tiktoken) and [Anthropic: token counting](https://docs.anthropic.com/en/docs/build-with-claude/token-counting).

## Fine-tuning

**What it is.** Fine-tuning continues training a pretrained model on your own examples so it learns a style, format or domain. Full fine-tuning updates every weight and needs a lot of memory. LoRA instead freezes the model and trains small low-rank matrices added to some layers, so only a tiny fraction of the weights change.
**Why it matters.** It is how you get a small model to do one job well, and the adapter you train is a file of a few megabytes.
**Do this.** Attach a LoRA adapter to a small model and check how few parameters are trainable. A real training run is part of this stage's project.

```python
from transformers import AutoModelForCausalLM
from peft import LoraConfig, get_peft_model

model = AutoModelForCausalLM.from_pretrained("Qwen/Qwen2.5-0.5B-Instruct")
config = LoraConfig(r=8, lora_alpha=16, lora_dropout=0.05,
                    target_modules=["q_proj", "v_proj"], task_type="CAUSAL_LM")
model = get_peft_model(model, config)
model.print_trainable_parameters()
```

**Tick it when** the printout shows well under 1 percent of parameters as trainable, and you can explain why that is possible.
**Read:** [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685) and the [PEFT docs](https://huggingface.co/docs/peft/index).

## Model quantization

**What it is.** Quantization stores weights with fewer bits, for example 8-bit integers instead of 16-bit floats, so the model uses less memory and often runs faster. The cost is rounding error. Methods such as LLM.int8, GPTQ and QLoRA are careful about which values to round and how, because a few large outlier weights can ruin a simple scheme.
**Why it matters.** Quantization is the reason a model that needs a data-center GPU in 16-bit can fit on your laptop in 4-bit.
**Do this.** Quantize a random weight matrix to int8 with one scale per tensor and with one scale per row, then add one outlier and compare the errors.

```python
import numpy as np

rng = np.random.default_rng(0)
W = rng.normal(size=(256, 256)).astype(np.float32)
W[0, 0] = 40.0                                   # one outlier weight

def quant(W, axis=None):
    scale = np.abs(W).max(axis=axis, keepdims=True) / 127
    return np.round(W / scale).astype(np.int8), scale

for label, axis in (("per-tensor", None), ("per-row", 1)):
    q, s = quant(W, axis)
    err = np.abs(W - q * s)[1:].mean()           # error away from the outlier row
    print(label, "mean error:", round(float(err), 5), "bytes:", q.nbytes, "vs", W.nbytes)
```

**Tick it when** per-row error is clearly lower than per-tensor error, and you can explain why one outlier hurts the per-tensor scale.
**Read:** [LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale](https://arxiv.org/abs/2208.07339) and [Transformers: quantization overview](https://huggingface.co/docs/transformers/main/en/quantization/overview).

## Stage project

Build a small command-line assistant on an open-weight model, with a tested prompt, a context budget and an adapter. One to two days.

1. Run a small instruction-tuned model locally with the Transformers library, and write a `chat(messages)` function around it.
2. Add the `fit` trimming function with a real token counter, so long chats never exceed a budget you choose.
3. Write 15 test cases for one task, such as extracting fields from emails. Compare two prompts with the harness from the prompt engineering topic and keep the better one.
4. Attach a LoRA adapter with PEFT and train it for a few minutes on 50 examples of your task, or load the model in 4-bit or 8-bit and measure memory use.

**Done when** the assistant answers in a terminal, a test script reports a score for both prompts, and you have a note with your token counts, memory use and the license of the model you chose.
