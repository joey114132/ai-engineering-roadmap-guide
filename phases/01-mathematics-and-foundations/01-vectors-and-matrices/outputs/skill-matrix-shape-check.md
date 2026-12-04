---
name: matrix-shape-check
description: Use when a matrix product raises a shape error, when you chain layers and are unsure of the order, or when you need to know which directions a square matrix only stretches.
---

# Matrix shape check

1. Write each operand as (rows, columns). In `A @ x` the columns of `A` must equal the length of `x`. The result has `A`'s rows.
2. For two steps, B first and then A, the single matrix is `A @ B`. Check the inner sizes match, and never swap the order: `A @ B` differs from `B @ A`.
3. For a square matrix, find the eigenvalues. A direction with eigenvalue 2 comes out twice as long on the same line. Repeating the matrix leans every arrow toward the eigenvector with the largest absolute eigenvalue.
4. Complex or missing real eigenvalues mean the matrix turns every arrow, as a rotation does. Say so instead of forcing a direction.

Return the shapes you checked, the product's shape, and the eigenvalues with their directions. Never edit the matrix to make the shapes fit.
