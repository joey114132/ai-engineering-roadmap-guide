---
name: shape-check
description: Use when array code raises a shape error, gives surprising numbers after a subtraction or division, or before standardizing features for a distance-based model.
---

# Shape check

1. Print the shape of every array in the expression. Write them one under another and line them up from the right: each pair must be equal or 1.
2. Name the axis you mean. `axis=0` goes down the rows and gives one result per column; `axis=1` gives one per row. Use `keepdims=True` when the result must stretch back across the original.
3. A silent success can still be wrong. A `(n,)` against `(n, 1)` broadcasts to `(n, n)` without any error, so check the result shape.
4. Before comparing rows by distance, standardize the columns, or confirm that the units are already comparable.
5. Check one value by hand on a small slice.

Return each shape, the axis used, and the result shape. Never reshape or transpose just to make an error go away.
