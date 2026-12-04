---
name: no-leak-preprocessing
description: Use when preparing a table for a model, to make sure every learned number comes from the train rows only.
---
# No-leak preprocessing
1. Split the rows first, with a fixed seed. Never look at the test rows to choose a step.
2. List every learned number: fill values, means, spreads, category lists, bin edges. Fit each on the train rows only.
3. Apply the learned numbers unchanged to train and test. Check the two matrices have the same columns.
4. Handle unseen categories (all zeros) and missing values (train median or most common) by rule, never by dropping test rows.
5. For any new column, say which old columns it came from and confirm it uses no test-only information.
6. Compare the scaled test mean with and without the leak. A large gap shows what the leak hides.
Return the learned numbers, the matrix shapes, and which step each came from. Never refit on test rows.
