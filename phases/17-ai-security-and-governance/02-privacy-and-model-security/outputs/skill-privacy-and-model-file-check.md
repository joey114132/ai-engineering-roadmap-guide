---
name: privacy-and-model-file-check
description: Use when you log or send user text to a model and must hide personal data, or when you download a model or dataset from a public source and are about to load it.
---

# Privacy and model file check

1. Run the redactor on a labelled sample. Count personal items hidden, missed, and harmless text damaged. Patterns miss names and addresses and may damage dates; say so and name a dedicated tool for names.
2. Before loading a downloaded model, record its format, source and hash. A pickle-based file can run code on load, so open it only with a loader that refuses globals, or prefer a numbers-only format.
3. Load it in a scratch environment first and watch for output or network calls you did not ask for.
4. Report the three counts and the load verdict.

Never log raw text first and redact later. Never unpickle a file from a source you cannot vouch for.
