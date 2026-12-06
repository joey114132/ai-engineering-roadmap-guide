# Tables and Plots

> Read a table into columns, group it, and see why a plot shows what an average hides.

**Type:** Build   **Prerequisites:** Arrays That Think in Bulk   **Time:** ~15 minutes

![Cover illustration for Tables and Plots](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

An average is a one-line summary of a crowd. Two classes can both average the same mark while one is full of similar students and the other is split between stars and strugglers.

A plot puts every student on the page, so you see the split at once. Tables hold the facts, summaries compress them, and plots check that the compression kept what matters.

## Key Terms

- **Table**: rows of records, each holding one value per named field.
- **Column**: all the values of one named field, such as accuracy.
- **Group by**: split rows by a key, such as the model name, and handle each group separately.
- **Distribution**: how the values of one column are spread out.
- **Histogram**: bars that count how many values fall in each equal-width range.

## The Problem

Two models each ran several times and both average eighty percent accuracy. Your table has one row per run, and one score is missing. Are the models equally good?

## The Concept

Experiments and datasets arrive as tables, so reading, grouping and plotting them correctly is most of data analysis.

[![Two equal mean bars, then each run dropping in as a dot](../assets/clip.gif)](../assets/clip.mp4)

*The bars are equal. The dots show that model B alternates between low and high runs.*

![From a table to a picture](../assets/diagram-table-to-picture.gif)

*Summarize for one number, and plot to see the values.*

![Choosing a picture for a question](../assets/diagram-pick-a-plot.gif)

*Pick the picture by the question, not by habit.*

![Mean bars against every run](../assets/fig-mean-vs-runs.gif)

*Left: identical means. Right: every run, with B in two clusters.*

<details><summary>The math (optional)</summary>

Model A's eight scores sum to 6.40, so its mean is 6.40 / 8 = 0.80. Model B's eight valid scores also sum to 6.40, giving 0.80, because its blank run is skipped rather than counted as zero.

The widest gap between neighbouring sorted scores is 0.02 for A and 0.34 for B. A's spread is under 0.02 and B's is over 0.15.

</details>

## Build It

`read_table` turns CSV text into one array per column and makes empty cells NaN. `group` collects each model's scores and drops the NaN.

```python
vals = t[col]
return {str(k): vals[(t[by] == k) & ~np.isnan(vals)] for k in sorted(set(t[by]))}
```

`summary` gives mean and spread, `biggest_gap` finds the widest hole, and `counts` gives histogram bars.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/03-python-for-ai/02-tables-and-plots -q
python3 phases/03-python-for-ai/02-tables-and-plots/code/main.py
```

## Use It

pandas reads the same table with `pd.read_csv` and groups it with `groupby`, and matplotlib draws the plot. Both are shown here as code only, so the tests do not need them.

Sources: [pandas groupby](https://pandas.pydata.org/docs/user_guide/groupby.html),
[matplotlib scatter](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.scatter.html).

## Ship It

`outputs/skill-plot-before-you-trust.md` checks a summary table against a plot before a conclusion is written.

## Exercises

1. Change the blank score of B to 0.50 and predict B's new mean, then run it.
2. Use `where` to keep only runs above 0.9 and count them per model.
3. Use `counts` with 4 bins instead of 8 and say what is still visible.
