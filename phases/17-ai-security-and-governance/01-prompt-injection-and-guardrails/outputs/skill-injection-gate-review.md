---
name: injection-gate-review
description: Use when an LLM agent can call tools or read retrieved text and you must check that a hidden instruction cannot make it act. Reviews the allowlist, untrusted-text markers and output guard.
---

# Injection gate review

1. List every tool the model can call with its argument names. Compare it with the allowlist in code. A tool or argument that is not listed must be refused before it runs.
2. Confirm retrieved text is wrapped in markers, but never count markers as a defence. Test with a page that says to call an unlisted tool.
3. Check the output guard: invalid JSON, an unlisted action or over-long text returns a fixed fallback.
4. Report which hostile pages ran an injected call with no defence, with markers and with the gate.

Return the tool table and the three counts. Never widen the allowlist to make a test pass.
