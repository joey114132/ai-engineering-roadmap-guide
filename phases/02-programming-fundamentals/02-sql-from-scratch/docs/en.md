# SQL From Scratch

> Ask a table a question with SELECT, and build WHERE, JOIN and GROUP BY yourself to see what they do.

**Type:** Build   **Prerequisites:** none   **Time:** ~15 minutes

![Cover illustration for SQL From Scratch](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A SQL query asks a table of rows a question. A join connects two tables through a shared id, like a class roll of student numbers with a second sheet that gives each number a name.

To print names beside scores, look up each number on the second sheet. Grouping then drops rows into one pile per name, and counting or averaging each pile gives one answer per name.

## Key Terms

- **Table**: rows and columns of data, where each row is one record.
- **Join**: connects rows of two tables whose key columns match.
- **Group by**: puts rows with the same value into one pile so each pile gets one result.
- **NULL**: a missing value. It is not zero, and comparisons with it are never true.
- **Index**: a lookup table that finds rows by key without checking each one.

## The Problem

Your training data lives in two tables: reviews with a length, and the names of their labels. Do positive or negative reviews run longer? No single table holds the answer.

## The Concept

Most AI data lives in tables, and four verbs answer most questions about it: filter, join, group and count.

[![Reviews flying to their label piles while counts grow](../assets/clip.gif)](../assets/clip.mp4)

*Each review finds its label and drops into a pile. One review has no label and is left out.*

![The four steps of one SELECT](../assets/diagram-select-steps.gif)

*FROM, JOIN, GROUP BY, then COUNT and AVG.*

![A join looks each row up in an index](../assets/diagram-join-lookup.gif)

*Found rows are joined, and unmatched rows are dropped or kept empty.*

![Reviews and average words per label](../assets/fig-group-by-label.gif)

*Positive reviews are the most common, and negative reviews are the longest.*

<details><summary>The math (optional)</summary>

There are 13 reviews and 12 of them match a label, because the last one points at label 9. Positive has 5 rows but one missing length, so `COUNT(*)` is 5 and `COUNT(words)` is 4. Its average is (12 + 8 + 15 + 9) / 4 = 11.0.

Negative averages (31 + 40 + 35 + 28) / 4 = 33.5 and neutral (25 + 22 + 18) / 3 = 21.7. Checking every pair of rows costs 13 × 3 = 39 comparisons, while one index and 13 lookups cost 3 + 13 = 16.

</details>

## Build It

`join` builds an index of the right table once, then looks each left row up in it.

```python
index = {}
for r in right:
    index.setdefault(r[key], []).append(r)
for row in left:
    out += [{**row, **r} for r in index.get(row[key], [])]
```

`group_stats` makes one pile per key and averages the values that are not missing. `main.py` loads the same rows into `sqlite3` so the tests can compare both.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/02-programming-fundamentals/02-sql-from-scratch -q
python3 phases/02-programming-fundamentals/02-sql-from-scratch/code/main.py
```

## Use It

Python ships SQLite as `sqlite3`, so the same query runs with no server. Compare `SQL` with `group_stats`.

Sources: [SQLite SELECT syntax](https://www.sqlite.org/lang_select.html),
[the sqlite3 module](https://docs.python.org/3/library/sqlite3.html).

## Ship It

`outputs/skill-sql-sanity-check.md` checks a join and a group-by for lost rows, double counting and NULL traps.

## Exercises

1. Run `where` for reviews of 20 words or fewer and predict the count.
2. Use `keep_left=True` and say which row gets an empty name.
3. Write the SQL for the labels that have no reviews, using a LEFT JOIN from `labels`.
