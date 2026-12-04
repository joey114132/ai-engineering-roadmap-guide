---
name: sql-sanity-check
description: Use when a SQL result looks off after a JOIN or GROUP BY, when counts differ between queries, or before trusting an aggregate over joined tables.
---

# SQL sanity check

1. Count rows before and after each JOIN. Fewer rows means unmatched keys were dropped by an inner join; more rows means a key repeats on the right side and rows were duplicated.
2. Find the orphans: select left rows whose key has no match (`LEFT JOIN ... WHERE right.key IS NULL`) and decide whether dropping them is intended.
3. Know the NULL rules: `COUNT(*)` counts rows, `COUNT(col)` and `AVG(col)` skip NULL, and `col > 5` is never true for NULL.
4. Check the grain: one output row per group. If you add a column that is not in GROUP BY or an aggregate, the result is ambiguous.
5. Cross-check one group by hand on a few rows.

Return the row counts at each step, the orphan keys, and the NULL columns involved. Never delete rows to make counts match.
