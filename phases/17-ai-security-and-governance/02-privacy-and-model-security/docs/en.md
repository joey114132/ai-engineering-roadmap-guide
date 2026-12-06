# Privacy and Model Security

> See what a pattern-based redactor catches, what it damages, and why a model file can run code.

**Type:** Build   **Prerequisites:** Python basics   **Time:** ~15 minutes

![Cover illustration for Privacy and Model Security](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

Privacy tools hide personal data before text is stored. A marker pen that blacks out anything shaped like a phone number also blacks out a date, and it skips a name written in plain words.

A downloaded model file can be like a parcel that follows the note inside when you open it. A file that holds only numbers has no note to follow.

## Key Terms

- **Personal data**: information that can identify a person, such as a name, an email or a phone number.
- **Redaction**: replacing personal data in text with a label before the text is logged or sent on.
- **Pickle**: Python's file format for saving objects. Loading one can run code stored inside it.
- **Safe loader**: a loader that refuses every code reference in the file, so only plain data comes through.
- **Supply chain**: everything you download and trust, such as model files and datasets, before your own code runs.

## The Problem

Your support bot logs every chat. You must hide emails and phone numbers first. Separately, you download a model from a public hub. How far does a simple pattern get you, and what does opening that file really do?

## The Concept

Patterns see shapes, not meaning, and a file format can carry code, so check both before you trust them.

[![Bars count hidden, damaged and missed items as log lines pass](../assets/clip.gif)](../assets/clip.mp4)

*Six log lines pass the redactor. Two harmless dates are damaged and two personal items are missed.*

![A log line ends up hidden, damaged or missed](../assets/diagram-redaction-outcomes.gif)

*Patterns see shapes, not meaning.*

![A model file loaded two ways](../assets/diagram-model-file.gif)

*A plain loader runs the file's code. A safe loader refuses it.*

![Counts of hidden, damaged and missed items](../assets/fig-redaction-score.gif)

*Four hidden correctly, two dates damaged, two names or addresses missed.*

<details><summary>The math (optional)</summary>

The six log lines hold 6 real items of personal data. The patterns hide 4 of them and miss 2, a name and a street address. They also hide 2 dates, because the phone pattern accepts a digit, seven or more digits, spaces or dashes, then a digit, and `2026-01-02` fits.

`safe_loads` raises on the first global the file names. The blob in the lesson names `print`, so it raises before anything runs. Plain lists and numbers name no global and load.

</details>

## Build It

`redact` swaps each match for a label. `score` compares what the patterns hid with what is really personal.

```python
PATTERNS = {"EMAIL": r"[\w.+-]+@[\w-]+\.[\w.-]+", "PHONE": r"\+?\d[\d\s().-]{7,}\d"}

class _NoGlobals(pickle.Unpickler):
    def find_class(self, module, name):
        raise pickle.UnpicklingError(f"global refused: {module}.{name}")
```

`Evil.__reduce__` returns `print`, so `pickle.loads` prints a message nobody asked for. `safe_loads` refuses it.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/17-ai-security-and-governance/02-privacy-and-model-security -q
python3 phases/17-ai-security-and-governance/02-privacy-and-model-security/code/main.py
```

## Use It

Presidio adds name-aware recognizers on top of patterns. Python's docs warn never to unpickle untrusted data, and safetensors stores tensors without code.

Sources: [Presidio](https://microsoft.github.io/presidio/),
[pickle warning](https://docs.python.org/3/library/pickle.html),
[safetensors](https://huggingface.co/docs/safetensors/index),
[European Data Protection Board](https://www.edpb.europa.eu/).

## Ship It

`outputs/skill-privacy-and-model-file-check.md` checks a log redactor and a model download before you trust them.

## Exercises

1. Add a pattern for a card number and test it on a harmless 16-digit order code.
2. Make the phone pattern skip dates and count again.
3. Write the three checks you would run before loading a downloaded model.
