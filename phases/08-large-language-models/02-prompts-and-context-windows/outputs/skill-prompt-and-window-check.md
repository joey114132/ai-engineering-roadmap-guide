---
name: prompt-and-window-check
description: Use when you change a prompt and need proof it is better, or when a chat assistant forgets something said earlier and you suspect the context window dropped it.
---

# Prompt and window check

1. Write at least five cases with known answers before you touch the wording. Score every prompt on the same cases by exact match, and change one thing at a time.
2. Report each prompt's hits out of cases. Never call a prompt better on one example.
3. For a forgetful chat, count the tokens of the system message, the history and the new turn against the window. Find which message was dropped first.
4. Pin facts that must survive in the system message, or summarise old turns, and say what budget that costs.
5. Use the provider's token counter, not word counts, for real limits.

Return the score table, the budget used and the first dropped message. Never invent a limit; read it from the model's documentation.
