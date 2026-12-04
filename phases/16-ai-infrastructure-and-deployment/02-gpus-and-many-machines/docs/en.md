# GPUs and Many Machines

> Split one training batch across several workers, check that the answer does not change, and see why more workers stop paying off.

**Type:** Build   **Prerequisites:** gradient descent, the idea of a GPU   **Time:** ~20 minutes

![Cover illustration for GPUs and Many Machines](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

Imagine sorting a huge pile of mail with friends. You deal the pile out, each person counts their own stack, and then everyone compares tallies to get the grand total.

Dealing out the pile makes counting fast. Comparing tallies takes time that does not shrink as friends join. So each new friend helps a little less than the last.

## Key Terms

- **Shard**: the slice of a batch that one GPU works on.
- **Data parallelism**: every GPU holds the full model and trains on its own shard.
- **All-reduce**: a step where every GPU ends up with the average of all the gradients.
- **Speedup**: how many times faster a step is than on one GPU.

## The Problem

A step on one GPU takes 128 ms. You add GPUs expecting a step 16 times faster. The GPUs spend more and more of each step talking to each other, so 16 GPUs make it only 2.8 times faster.

## The Concept

Data parallelism changes nothing about what is learned, only how fast.

[![Lines from one worker and four workers lie on top of each other while training](../assets/clip.gif)](../assets/clip.mp4)

*Each colour is one worker's shard. One worker and four workers learn the same line.*

![A batch is dealt out, gradients are averaged, every GPU takes the same step](../assets/diagram-parallel-step.png)

*All GPUs end each step with the same weights.*

![Compute time shrinks with more GPUs while communication time stays](../assets/diagram-compute-vs-comms.png)

*Communication is the part that does not shrink.*

![Time per step split into compute and communication, and speedup against GPU count](../assets/fig-speedup.png)

*Past 8 GPUs, communication is most of the step.*

<details><summary>The math (optional)</summary>

Compute per step is `256 × 0.5 / k` ms for `k` GPUs. An all-reduce over a ring costs `2(k−1)/k × 20` ms, a form NCCL's own documentation uses.

For `k = 16` that is `8 + 37.5 = 45.5` ms against 128 ms, a speedup of 2.81. The ceiling is `128 / 40 = 3.2` however many GPUs you add.

</details>

## Build It

Each worker finds the gradient of its own shard. The average must be weighted by shard size, or uneven shards give a different answer from one big batch.

```python
def allreduce(grads, sizes):
    total = sum(sizes)
    return [sum(g[i] * n for g, n in zip(grads, sizes)) / total for i in range(2)]
```

The tests check that this weighted average equals the full-batch gradient exactly, and that one worker and four workers produce the same loss at every step.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/16-ai-infrastructure-and-deployment/02-gpus-and-many-machines -q
python3 phases/16-ai-infrastructure-and-deployment/02-gpus-and-many-machines/code/main.py
```

## Use It

PyTorch's DistributedDataParallel runs this loop on real GPUs. Ray runs Python functions as tasks across a cluster of machines, and Kubernetes schedules the GPUs. Compare their setup with `shard`, `allreduce` and `step_time`.

Sources: [PyTorch DDP tutorial](https://pytorch.org/tutorials/beginner/ddp_series_intro.html),
[NCCL performance notes](https://github.com/NVIDIA/nccl-tests/blob/master/doc/PERFORMANCE.md),
[Ray Core walkthrough](https://docs.ray.io/en/latest/ray-core/walkthrough.html).

## Ship It

`outputs/skill-scaling-check.md` checks a multi-GPU plan for its expected speedup and its communication share.

## Exercises

1. Set `RING_MS` to 5 and find how many GPUs still give an efficiency above 50 percent.
2. Replace the weighted average in `allreduce` with a plain mean and read which test fails.
3. Raise `BATCH` to 1024 and say why the speedup improves.
