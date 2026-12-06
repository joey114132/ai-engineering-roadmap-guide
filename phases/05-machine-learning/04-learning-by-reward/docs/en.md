# Learning by Reward

> Reinforcement learning: an agent learns what to do from rewards, with no answer key.

**Type:** Build   **Prerequisites:** Fit a Line, Draw a Boundary   **Time:** ~20 minutes

![Cover illustration for Learning by Reward](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

Think of training a dog. You never explain the trick. The dog tries things, and a treat tells it which tries were good. Over many tries it repeats what led to treats.

Reinforcement learning works like that. An agent acts, the world answers with a new situation and a reward, and the agent adjusts so that future rewards grow.

## Key Terms

- **Agent**: the learner that picks actions.
- **Reward**: a number the world gives after an action.
- **Q-value**: the expected total future reward of taking an action in a state.
- **Discount (gamma)**: how much a reward one step later is worth today.
- **Exploration**: sometimes trying a random action to find something better.

## The Problem

A corridor has six cells in a row. The agent starts at the left end and a reward waits at the right end. Moving left at the wall does nothing. The agent knows none of this and must find the shortest way.

## The Concept

Q-learning keeps a table of Q-values. After each move it nudges one entry toward the reward it just saw plus the best value of the next cell.

[![Episodes shrink to the shortest walk while Q-values spread from the goal](../assets/clip.gif)](../assets/clip.mp4)

*The first episode wanders for 26 steps. By episode 7 the agent walks 5 steps, and values spread backward from the goal.*

![The agent and world loop](../assets/diagram-reward-loop.gif)

*Each move returns a new cell and a reward.*

![One Q-learning update in four steps](../assets/diagram-q-update.gif)

*The nudge moves a Q-value toward a target built from the reward.*

![Steps per episode and learned values](../assets/fig-steps-and-values.gif)

*A random walk needs 26 steps on average. The learned values match gamma to the power of the steps left.*

<details><summary>The math (optional)</summary>

The update is Q(s, a) becomes Q(s, a) + alpha times (r + gamma times the best Q of the next cell - Q(s, a)).

With gamma 0.9, the reward arrives on the fifth move from cell 0, so it is discounted four times. The value settles near 0.9 to the power of 4, about 0.66.

</details>

## Build It

The environment is two lines: move, clip at the wall, reward at the goal.

```python
s2 = min(max(s + (1 if a else -1), 0), GOAL)
return s2, float(s2 == GOAL), s2 == GOAL
```

The learning step is one update per move.

```python
Q[s, a] += alpha * (r + gamma * Q[s2].max() * (not done) - Q[s, a])
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/05-machine-learning/04-learning-by-reward -q
python3 phases/05-machine-learning/04-learning-by-reward/code/main.py
```

## Use It

Real projects use libraries such as Gymnasium for environments and Stable-Baselines3 for algorithms. Their agents follow the same loop: act, observe a reward, update.

Sources: [Gymnasium documentation](https://gymnasium.farama.org/).

## Ship It

`outputs/skill-reward-check.md` checks that a reward leads where you meant it to.

## Exercises

1. Set `gamma` to 0.5 and read the Q-values. Why do far cells look nearly worthless?
2. Set `eps` to 1.0. Does the learned policy change? Does the walk get shorter?
3. Move the reward to cell 3 and rerun. Which cells change?
