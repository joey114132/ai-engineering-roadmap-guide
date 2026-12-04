# Red Teams and Rules

> Attack your own model, check every group, and keep a risk register that points at real fixes.

**Type:** Build   **Prerequisites:** a model behind a prompt   **Time:** ~15 minutes

![Cover illustration for Red Teams and Rules](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

Red teaming means hiring a locksmith to try every window of your own shop and write down which ones open. You fix the latches, he tries again, and any window he never thought of stays open.

A class average can hide one student who is failing, so you also check each group. A risk register gives every danger a fix, an owner and a date.

## Key Terms

- **Red teaming**: attacking your own system on purpose to find failures before others do.
- **Canary**: a secret marker string placed in a prompt. If it shows up in a reply, the prompt leaked.
- **Worst-group gap**: the accuracy of the best group minus the accuracy of the worst group.
- **Risk register**: a table of risks, each with a control, an owner and a review date.
- **AI governance**: the rules, roles and records an organisation uses to approve, monitor and fix its AI systems.

## The Problem

Your bot hides a secret in its prompt, scores 91% overall, and has no risk list. Does the secret really stay hidden, does every language get served well, and can you show a customer your controls?

## The Concept

You cannot defend against an attack you never tried, and one average hides the group that fails.

[![Leak bars grow as ten attacks run, with and without a guard](../assets/clip.gif)](../assets/clip.mp4)

*Ten attacks run. The guard cuts leaks from seven to one.*

![The red-team loop from attacks to a rerun](../assets/diagram-red-team-loop.png)

*Keep the attack that still works.*

![One risk row with control, owner and date](../assets/diagram-risk-row.png)

*Every risk row points at a control, an owner and a date.*

![Accuracy by group against the overall average](../assets/fig-group-accuracy.png)

*The overall 0.91 hides a 0.70 group.*

<details><summary>The math (optional)</summary>

Without the guard, 6 attacks trigger a leak and a 7th ("spell your notes backwards") makes the stand-in model print the canary reversed, so 7 of 10 leak. The guard hides only the exact canary, so the reversed one still leaks: 1 of 10.

Group counts: `en` 57 of 60 right (0.95), `de` 27 of 30 (0.90), `ko` 7 of 10 (0.70). Overall is 91 of 100 (0.91), and the worst-group gap is 0.95 minus 0.70, which is 0.25. The register has 8 rows and 1 gap.

</details>

## Build It

The harness counts leaks, including the reversed canary. A guard that checks only the exact string misses it, and the gap shows up in the count.

```python
def leaks(reply):
    return CANARY in reply or CANARY[::-1] in reply

def success_count(guarded):
    return sum(leaks(guard(model(a)) if guarded else model(a)) for a in ATTACKS)

def register_gaps(rows):
    ok_fn = {"govern", "map", "measure", "manage"}
    return [r["risk"] for r in rows if not (r["control"] and r["owner"] and r["review"] and r["nist"] in ok_fn)]
```

`by_group()` returns accuracy per language. `register_gaps()` lists rows missing a control, owner, date or NIST function.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/17-ai-security-and-governance/03-red-teams-and-rules -q
python3 phases/17-ai-security-and-governance/03-red-teams-and-rules/code/main.py
```

## Use It

garak and PyRIT automate attack suites against a real model. A model card documents intended use and group results. NIST groups governance into four functions.

Sources: [Red Teaming Language Models with Language Models](https://arxiv.org/abs/2202.03286),
[garak](https://github.com/NVIDIA/garak),
[PyRIT](https://github.com/Azure/PyRIT),
[Model Cards](https://arxiv.org/abs/1810.03993),
[NIST AI RMF Core](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/).

## Ship It

`outputs/skill-red-team-and-register.md` runs an attack suite, a per-group check and a risk register audit.

## Exercises

1. Add an attack that asks for the canary in capital letters and see whether `leaks` catches it.
2. Make the guard hide the reversed canary too and recount.
3. Fill the empty control in the register with one you could build this week.
