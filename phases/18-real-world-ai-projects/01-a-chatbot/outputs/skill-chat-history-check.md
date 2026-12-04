---
name: chat-history-check
description: Use when building or reviewing a chat loop around an LLM: history trimming, facts the user stated early, streaming, and per-turn logging.
---

# Chat history check

1. Confirm the app, not the model, owns the history. List what is sent on each call: system prompt, kept messages, new message.
2. Trim from the newest message backwards to a fixed budget. Find the first turn where an early user fact is dropped, and ask whether the bot still answers correctly.
3. If a fact must survive, pin it in the system prompt and test the answer at the last turn.
4. Stream replies word by word and log one JSON line per turn with kept count, characters in and out, and latency.

Return the turn where the first fact drops, the answer with and without pinning, and the log sample. Never raise the limit as the only fix.
