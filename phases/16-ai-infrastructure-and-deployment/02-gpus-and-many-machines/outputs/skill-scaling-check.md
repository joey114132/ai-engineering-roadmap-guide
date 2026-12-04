---
name: scaling-check
description: Use when planning multi-GPU or multi-machine training, when a scale-up gives less speedup than expected, or when checking that parallel training matches the single-worker result.
---

# Scaling check

1. Measure the single-GPU step time and split it into compute and everything else.
2. Estimate the all-reduce time from gradient size and link speed. It grows toward a ceiling as workers are added.
3. Compute the speedup and the efficiency for the planned GPU count. Efficiency under 50 percent means the next GPU buys little.
4. Confirm correctness: the gradient average must be weighted by shard size, and a one-worker run must give the same loss curve.
5. Suggest the cheapest fix first: a larger per-GPU batch, then faster links, then fewer GPUs.

Return the speedup, the efficiency, the communication share of a step, and one recommended change. Never report a speedup that was not measured or derived from stated numbers.
