---
name: sequence-memory-check
description: Use when a sequence model ignores early context, when choosing between a plain RNN, an LSTM and attention for long inputs, or when you need to measure how far back a model really remembers.
---

# Sequence memory check

1. Build a probe: feed one pulse at step one, then silence. Run the same sequence without the pulse.
2. For each length t in a spread such as 1, 6, 12, 24, record how much the last hidden state differs between the two runs.
3. A curve that falls by more than half per step is a vanishing memory. A forget gate near 1 or attention fixes it; attention reaches any step in one hop.
4. Say which lengths still work, and name the weakest point.

Return the table of lengths and remembered amounts, and a one-line recommendation. Never conclude from one length.
