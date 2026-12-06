# Memory in Sequences

> See why a plain recurrent network forgets, and how gates and attention keep a signal alive.

**Type:** Build   **Prerequisites:** a neural network from scratch, convolutions   **Time:** ~15 minutes

![Cover illustration for Memory in Sequences](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A recurrent network reads one word at a time and keeps a running note, the hidden state. Picture a note passed down a line of students who each rewrite it. After a few passes the first message is gone.

A gated cell puts a lock on the note: a gate decides what to keep. Attention skips the line and lets the last reader look straight at any earlier word.

## Key Terms

- **Hidden state**: the running note a recurrent network rewrites after reading each new input.
- **RNN**: a network that reuses the same step on every item of a sequence, carrying the hidden state along.
- **Gate**: a number between 0 and 1 that says how much of something to let through.
- **LSTM**: a recurrent cell with forget, input and output gates around a memory cell.
- **Attention**: a weighted look at every earlier item, so distant words are one hop away.

## The Problem

To write "keys ... are", the model must remember "keys" across many words. The note it carries is rewritten at every step, so the early words fade. How can a signal survive dozens of steps?

## The Concept

Language needs long memory, and the fixes are the gates inside LSTMs and the direct look of attention in transformers.

[![Three curves show how much of an early pulse is left over time](../assets/clip.gif)](../assets/clip.mp4)

*The plain RNN loses the pulse fast while the other two keep it.*

![A plain RNN multiplies the memory at every step](../assets/diagram-rnn-unrolled.gif)

*Each step keeps about half, so little is left after twelve.*

![A gated cell has forget, input and output gates](../assets/diagram-gates.gif)

*The forget gate decides how much old memory stays.*

![Signal left after 24 steps against forget gate value](../assets/fig-forget-gate.gif)

*A forget gate near 1 keeps the signal for a long time.*

<details><summary>The math (optional)</summary>

The plain cell is `h = tanh(0.5 h + x)`. A pulse of 1 leaves 0.762 at step 1, 0.022 at step 6 and 0.0003 at step 12. The gated cell with forget gate 0.95 leaves 0.718 at step 1, 0.483 at step 12 and about 0.28 at step 24. The memory keeps 0.31 after 23 forget steps (0.95 multiplied 23 times), and the output gate shows 0.28.

Attention gives the pulse's step a score of 6 and every other step 0, so its weight is `e^6 / (e^6 + T - 1)`. That is 0.95 at T = 24 steps, reached in one hop. A plain RNN needs 19 hops over 20 steps.

</details>

## Build It

Both cells run over the same pulse. The gated one multiplies old memory by the forget gate, not by a shrinking weight.

```python
def rnn_run(xs, w=0.5, u=1.0):
    h, out = 0.0, []
    for x in xs:
        h = float(np.tanh(w * h + u * x))
        out.append(h)
    return out

def remembered(run, t, **kw):
    pulse, silent = run([1.0] + [0.0] * (t - 1), **kw), run([0.0] * t, **kw)
    return float(abs(pulse[-1] - silent[-1]))
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/06-deep-learning/03-memory-in-sequences -q
python3 phases/06-deep-learning/03-memory-in-sequences/code/main.py
```

## Use It

PyTorch has `torch.nn.LSTM` with learned gates. Train it on a "repeat the first item" task and compare how far back it remembers.

Sources: [torch.nn.LSTM](https://docs.pytorch.org/docs/stable/generated/torch.nn.LSTM.html),
[Attention Is All You Need](https://arxiv.org/abs/1706.03762).

## Ship It

`outputs/skill-sequence-memory-check.md` probes how far back a sequence model remembers a signal.

## Exercises

1. Set `w=1.0` in `rnn_run` and describe what the memory does.
2. Pass `bf=logit(0.99)` to `lstm_run` and read `remembered` at 24 steps.
3. Move the pulse to the middle of the sequence and predict `remembered`.
