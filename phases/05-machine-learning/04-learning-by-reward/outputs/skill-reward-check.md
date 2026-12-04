---
name: reward-check
description: Use when designing or debugging a reinforcement learning setup, to check that the reward leads where intended and that the agent can learn from it.
---
# Reward check
1. Write what the reward pays for in one sentence and ask whether an unintended shortcut earns it too.
2. Run a random policy and record its average steps and reward as the baseline.
3. Make sure the agent can reach a reward at all. If not, exploration or the reward layout needs work.
4. Compare learned values with what the discount predicts for a known path.
5. Watch the steps per episode. If they do not fall toward the known shortest path, suspect the learning rate or the exploration rate.
Return the baseline, the learned result and any shortcut that earns the reward unintended.
