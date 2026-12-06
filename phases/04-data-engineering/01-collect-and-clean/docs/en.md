# Collect and Clean

> Gather data politely, then fix it by rules you can name before any model sees it.

**Type:** Build   **Prerequisites:** basic Python   **Time:** ~15 minutes

![Cover illustration for Collect and Clean](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

Cleaning data is like tidying a class survey before you add up the answers. One student wrote "n/a" for age, another typed an age no person can have, and one form was handed in twice.

If you add up the sheet as it is, the repeated form counts twice and the impossible age drags the average up. A cleaning rule fixes each problem the same way every time.

## Key Terms

- **robots.txt**: a file where a site says which paths automated visitors may fetch. A polite collector reads it first.
- **Duplicate**: a row repeated exactly. Keeping every copy makes one fact count twice.
- **Missing value**: a cell with no usable answer. Keep it empty, never turn it into 0.
- **Normalise**: give one thing one spelling, so stray spaces and capital letters in a city name become one name.

## The Problem

A model learns whatever the table says, mistakes included. Your table has a repeated row, text where numbers belong, an age of 410 and four spellings of two cities. How do you fix it without hiding what you changed?

## The Concept

Collection decides what data exists, and cleaning decides whether it can be trusted.

[![A messy table fixed one step at a time](../assets/clip.gif)](../assets/clip.mp4)

*Each step changes the table, and the counts below it follow.*

![Ask robots.txt before fetching a page](../assets/diagram-polite-fetch.gif)

*Check the rules first, then fetch.*

![Four cleaning steps in order](../assets/diagram-cleaning-steps.gif)

*Each step is a small rule applied to every row.*

![Counts of rows, missing ages and city spellings after each step](../assets/fig-counts-by-step.gif)

*Missing ages rise from 0 to 3 because the problems stop hiding as text.*

<details><summary>The math (optional)</summary>

The raw table has 6 rows. Dropping the repeat leaves 5. The ages `"n/a"`, `"410"` and `"-1"` all become missing, so missing ages go from 0 to 3. Four spellings of a city (`" Seoul"`, `"busan"`, `"SEOUL "`, `"Busan"`) collapse to 2 names, Seoul and Busan.

Cleaning is idempotent: `clean(clean(x)) == clean(x)`. That is why you can rerun a pipeline safely.

</details>

## Build It

Rules for fetching are text, so we test them without a network.

```python
def can_fetch(robots_txt, url, agent="learner"):
    rp = robotparser.RobotFileParser()
    rp.parse(robots_txt.splitlines())
    return rp.can_fetch(agent, url)
```

Cleaning is four small functions applied in order. A cell that cannot be read becomes `None`.

```python
def to_number(text):
    try:
        return float(text)
    except (TypeError, ValueError):
        return None

def valid_age(x):
    return x if x is not None and 0 <= x <= 120 else None
```

`stages()` returns the table after each step, and `metrics()` counts rows, missing cells and spellings.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/04-data-engineering/01-collect-and-clean -q
python3 phases/04-data-engineering/01-collect-and-clean/code/main.py
```

## Use It

pandas does each step in one call: `drop_duplicates`, `to_numeric(errors="coerce")`, `str.strip().str.title()`. Compare its missing counts with `metrics()`.

Sources: [RFC 9309, Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309),
[pandas missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html).

## Ship It

`outputs/skill-clean-a-table.md` lists the checks to run on any new table before modelling.

## Exercises

1. Add a row with age `"120"` and predict whether `valid_age` keeps it.
2. Change `valid_age` to turn bad ages into 0 and see what happens to an average.
3. Write a `robots.txt` that blocks `/blog/` and test `can_fetch` on one blog URL.
