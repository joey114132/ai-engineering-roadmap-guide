---
name: pick-a-model-server
description: Use when you must download a model for an application, pick where to run it (laptop runner or GPU server), or explain why a model server feels slow under many users.
---

# Pick a model server

1. Pin the model by its commit id, never by a branch name, and record the id next to the app's version.
2. One user or a private tool on a laptop: a local runner with a quantized file is enough.
3. Many users on GPUs: use a server with continuous batching and paged KV memory. Measure the busy share of slots (work over slot-steps) and the step when each reply leaves.
4. Compare static and continuous on your real reply lengths before choosing. Equal lengths make them tie.

Return the pinned id, the chosen runner with one reason, and the busy share. Never ship a model referenced only by `main`.
