# Preprocessing and Features

> Turn a cleaned table into numbers a model can use, without peeking at the test rows.

**Type:** Build   **Prerequisites:** Collect and Clean   **Time:** ~15 minutes

![Cover illustration for Preprocessing and Features](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

Preprocessing fills gaps and puts columns on one scale. Each step learns a number from the data, such as the middle value that fills a gap.

Learn those numbers from the practice rows only. If the exam rows join in, the average moves toward them, so the exam looks more like practice than it is, and your score will look better than it will be in real use.

## Key Terms

- **Imputation**: filling a gap with a learned value, such as the median of the training rows.
- **Standardisation**: shifting a column to mean zero and spread one, so columns share one scale.
- **One-hot encoding**: turning a category into one yes-or-no column per category.
- **Feature engineering**: building a new column from old ones, such as a flag for age 45 or older.
- **Data leakage**: test-row information sneaking into training, which makes scores look better than they are.

## The Problem

Your table has twelve people, two missing ages, and cities as words. A model needs numbers. If you scale before splitting, test ages quietly shape the scaling. How do you prepare the table without that leak?

## The Concept

Split first, learn the numbers on the train rows, then apply those same numbers to everything.

[![Dots slide from raw ages to scaled ages](../assets/clip.gif)](../assets/clip.mp4)

*Gaps fill with the train median, then every dot is scaled with train numbers.*

![Learn on train, reuse on test](../assets/diagram-fit-on-train.png)

*The test rows only receive numbers. They never change them.*

![Raw columns become features](../assets/diagram-columns-to-features.png)

*Each raw column turns into one or more model-ready columns.*

![Test rows against train rows, and the honest and leaky test mean](../assets/fig-leak-gap.png)

*Fitting on all rows pulls the test mean from -1.93 to -1.09 and hides the gap.*

<details><summary>The math (optional)</summary>

Standardising uses `z = (x - mean) / std`, with the mean and std taken from the train rows after gaps are filled with the train median.

Here the split gives 9 train rows and 3 test rows. The train median is 45, the mean is 45 and the std is 6.73. The three test ages are 36, 29 and 31, so their scaled mean is -1.93. Using all 12 rows for the mean and std instead gives -1.09. The test rows look closer to train than they are.

</details>

## Build It

Learn from train rows, then apply. The same two functions serve both.

```python
def fit_numeric(x):
    med = np.nanmedian(x)
    filled = np.where(np.isnan(x), med, x)
    return {"median": med, "mean": filled.mean(), "std": filled.std()}

def apply_numeric(p, x):
    return (np.where(np.isnan(x), p["median"], x) - p["mean"]) / p["std"]
```

`transform()` stacks the scaled age, one column per train city and the age flag. An unseen city becomes all zeros, and a missing city takes the most common train city.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/04-data-engineering/02-preprocessing-and-features -q
python3 phases/04-data-engineering/02-preprocessing-and-features/code/main.py
```

## Use It

scikit-learn bundles this as `ColumnTransformer` with `SimpleImputer`, `StandardScaler` and `OneHotEncoder`. Call `fit` on the train split only, then `transform` on both, and compare with `transform()`.

Sources: [scikit-learn preprocessing](https://scikit-learn.org/stable/modules/preprocessing.html),
[common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html).

## Ship It

`outputs/skill-no-leak-preprocessing.md` is a checklist that catches leakage before a model is trained.

## Exercises

1. Change the age flag to 40 and predict how many rows flip.
2. Call `fit_numeric` on all rows, then compare the scaled test mean with `leak_gap`.
3. Add a city named Jeju to the test rows only and say what `transform()` returns.
