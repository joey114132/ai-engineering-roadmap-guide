# Model Hubs and Servers

> Download an exact model version, then keep the GPU busy while many people use it.

**Type:** Build   **Prerequisites:** Chains and Graphs   **Time:** ~15 minutes

![Cover illustration for Model Hubs and Servers](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A model hub is a library of editions. The branch name means "newest edition", and a commit id is one exact printing.

A model server is a cafe with a few chairs. If every group must leave together, the quick eaters sit idle until the slowest one finishes. A good cafe seats a waiting guest as soon as any chair empties.

## Key Terms

- **Hub**: a website that keeps model files in versioned folders and lets programs download them.
- **Commit id**: a code naming one exact saved version of those files. It never changes.
- **Slot**: one place in the running batch where the model writes one reply.
- **Continuous batching**: the server refills a slot the moment its reply ends, instead of waiting for the whole batch.
- **KV cache**: memory holding what the model already read, so it need not read it again for each new token.

## The Problem

Six users ask for replies of different lengths. A server that works in fixed groups of three makes the short replies wait for the long one. How can the same GPU finish them sooner?

## The Concept

A real AI product downloads one pinned model and serves many users, so every idle slot turns into waiting time for someone.

[![Six replies filling three slots, static against continuous batching](../assets/clip.gif)](../assets/clip.mp4)

*The same six replies finish at step 15 with static batches and at step 9 with continuous batching.*

![A branch name resolves to a fixed commit id](../assets/diagram-hub.gif)

*Pin the commit id, not the branch.*

![A scheduler refills slots and hands out KV blocks](../assets/diagram-server.gif)

*The scheduler works every step.*

![Finish step per reply and KV memory held](../assets/fig-latency-and-memory.gif)

*Short replies leave early, and blocks hold less memory.*

<details><summary>The math (optional)</summary>

Replies of 8, 2, 2, 7, 2, 2 tokens use three slots. Static batches end at their longest reply, so the run takes 8 + 7 = 15 steps. Continuous batching ends at step 9.

Busy share is work over slot-steps: 23 / (15 × 3) = 51% against 23 / (9 × 3) = 85%. For the KV cache, reserving 8 slots per reply holds 6 × 8 = 48. Blocks of 2 need 4 + 1 + 1 + 4 + 1 + 1 = 12 blocks, which is 24 slots for 23 used.

</details>

## Build It

Pushing the same repo again moves the branch, while the old commit id still returns the old files.

```python
def pull(self, repo, ref="main"):
    cid = self.branches.get((repo, ref), ref)
    return cid, self.commits[(repo, cid)]
```

The continuous scheduler fills free slots, advances one step, and frees a slot when a reply is done.

```python
while waiting or running:
    while waiting and free:
        running[waiting.pop(0)] = [free.pop(0), t, 0]
    t += 1
    for i in list(running):  # a reply that reaches its length leaves
        ...
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/12-ai-frameworks-and-libraries/02-model-hubs-and-servers -q
python3 phases/12-ai-frameworks-and-libraries/02-model-hubs-and-servers/code/main.py
```

## Use It

Hugging Face is the main model hub, and `huggingface_hub` downloads from Python. Transformers loads a pretrained model through one `pipeline` call. vLLM serves on GPUs with PagedAttention and continuous batching. Ollama runs a quantized model on a laptop. Compare vLLM's scheduler with `continuous`.

Sources: [Hugging Face Hub documentation](https://huggingface.co/docs/hub/index),
[Transformers documentation](https://huggingface.co/docs/transformers/index),
[PagedAttention paper](https://arxiv.org/abs/2309.06180), [Ollama](https://ollama.com/).

## Ship It

`outputs/skill-pick-a-model-server.md` pins a model version and picks between a laptop runner and a GPU server.

## Exercises

1. Set `SLOTS` to 2 and predict both totals before running.
2. Give all six replies the same length and say why both batchers tie.
3. Pull by branch after a second push and say which files you get.
