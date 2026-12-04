# Arrays That Think in Bulk

> Do one operation on a whole table of numbers at once, and learn the shape rule that makes it work.

**Type:** Build   **Prerequisites:** Vectors and Matrices   **Time:** ~15 minutes

![Cover illustration for Arrays That Think in Bulk](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

Think of a teacher adjusting a whole class's marks. She does not recompute each mark by hand. She says "subtract the class average from everyone", and the single instruction is applied to every row.

Arrays work this way. You give one instruction about a whole table, and the library repeats it on every row, far faster than a hand-written loop.

## Key Terms

- **Shape**: how many rows, columns and so on a grid of numbers has, written as a tuple such as (6, 2).
- **Array**: a block of numbers of one type with a fixed shape.
- **Broadcasting**: stretching a smaller array across a bigger one so they can be combined.
- **Standardize**: rescale each column to average zero and equal spread, so no column dominates.
- **Axis**: the direction an operation runs along, such as down the rows.

## The Problem

You have six emails described by two numbers, their length and their link count. You want the email most similar to email 0, but length is in hundreds and links in single digits. Which number decides?

## The Concept

Nearly every model input is an array, so speed and correct shapes decide whether data prep is a few lines or a loop.

[![Six points moving from raw units to standardized units](../assets/clip.gif)](../assets/clip.mp4)

*After each column is rescaled, the nearest neighbour of email 0 changes from email 1 to email 2.*

![One row of means used on every row](../assets/diagram-stretch-mean.png)

*The mean row is stretched down every row, not copied.*

![The broadcasting rule](../assets/diagram-broadcast-rule.png)

*Sizes must be equal or 1, checked from the right.*

![Distances before and after standardizing](../assets/fig-nearest-before-after.png)

*Raw distances follow length. Standardized distances count both columns.*

<details><summary>The math (optional)</summary>

The mean length is 1545 / 6 = 257.5 and the mean link count is 28 / 6 = 4.67. The spread (standard deviation) is 122.7 for length and 2.98 for links.

Raw, email 0 to email 1 is √(5² + 8²) = 9.43 and to email 2 is 70, so length wins. Standardized, they are 2.68 and 0.57, because 8 links now count as 2.7 spreads.

</details>

## Build It

`broadcast_shape` lines two shapes up from the right and checks each pair. `standardize` is one line, and `standardize_loop` does it with three passes of Python loops.

```python
def standardize(X):
    return (X - X.mean(axis=0)) / X.std(axis=0)
```

`pairwise` uses shapes (n, 1, k) and (1, n, k) to get every distance at once.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/03-python-for-ai/01-arrays-that-think-in-bulk -q
python3 phases/03-python-for-ai/01-arrays-that-think-in-bulk/code/main.py
```

## Use It

NumPy does this with `np.broadcast_shapes` and `keepdims=True`. A shape error such as `(6, 2) - (6,)` means the wrong axis was averaged.

Sources: [NumPy broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html),
[numpy.broadcast_shapes](https://numpy.org/doc/stable/reference/generated/numpy.broadcast_shapes.html).

## Ship It

`outputs/skill-shape-check.md` finds shape and axis mistakes in array code before they quietly give wrong numbers.

## Exercises

1. Predict the shape of `np.ones((5, 1, 3)) + np.ones((4, 1))`, then check it.
2. Standardize with `axis=1` by mistake and describe what is wrong with the result.
3. Add a third column to `X` and see whether email 0's nearest neighbour changes.
