---
name: sampling-settings
description: Use when generated text repeats itself, rambles or turns to nonsense, or when you must choose temperature, top-k and top-p for a task.
---

# Sampling settings

1. Name the symptom. Loops and repeated phrases mean too little randomness: raise temperature a little or turn on sampling. Nonsense means too much: lower temperature or cut the tail.
2. Prefer top-p for open text because it adapts: it keeps few words when the model is sure and more when it is unsure. Use top-k when you need a hard cap on choices.
3. For tasks with one right answer, such as extraction or code, use greedy or a low temperature.
4. Change one dial at a time with a fixed seed and compare outputs on several prompts.
5. Check the library's current defaults and parameter names in its documentation, not from memory.

Return the setting chosen, the symptom it fixes and the trade-off. Never promise quality from a setting you did not test.
