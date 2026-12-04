---
name: diffusion-check
description: Use when you must explain how a diffusion model generates data, or sanity-check a noise schedule, step count or sampler before training or sampling.
---

# Diffusion check

1. Print the signal weight sqrt(alpha_bar) at the first, middle and last step. It should start near 1 and end near 0; if the last value is not small, sampling will not start from pure noise.
2. Check that the jump formula matches adding noise step by step on a small test, using the mean and variance.
3. With known noise, confirm the original is recovered exactly. If not, the schedule indexing is off.
4. Fewer sampling steps are faster but coarser; change one setting at a time with a fixed seed.
5. Read the scheduler's current parameter names in the library documentation, not from memory.

Return the schedule summary, the checks that passed and the one setting you would change first.
