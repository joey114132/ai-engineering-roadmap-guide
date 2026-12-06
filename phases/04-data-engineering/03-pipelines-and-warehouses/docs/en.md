# Pipelines and Warehouses

> Move data from raw files to tables a question can be asked of, in steps you can safely rerun.

**Type:** Build   **Prerequisites:** Collect and Clean, basic SQL   **Time:** ~15 minutes

![Cover illustration for Pipelines and Warehouses](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A shop's receipts arrive every day, and every day the same steps turn them into a sales summary. A pipeline is that routine, written down so it runs the same way each time.

Keep the untouched receipts first. If the summary rule has a mistake, fix the rule and rebuild from the receipts, instead of going back to the shop. A warehouse then stores the summaries in tables.

## Key Terms

- **ETL**: extract, transform, load. Reshape the data in code first, then store only the result.
- **ELT**: extract, load, transform. Store the raw data first, then reshape it inside the database with SQL.
- **Idempotent**: running it twice leaves the same result as running it once.
- **Fact table**: a table of measured events or totals, such as money spent per day.
- **Dimension table**: a small table of names that facts point to, such as users.

## The Problem

Six raw purchase rows arrive, and one amount says "x". You want daily totals per user and one query that answers "how much did each user spend?". You also need to rerun the job tomorrow without doubling anything.

## The Concept

A pipeline is extract, load and transform, written so a rerun is harmless.

[![Raw rows travel through SQL into daily totals](../assets/clip.gif)](../assets/clip.mp4)

*Copies of the six raw rows pass the SQL gate. The bad row is rejected and four totals build up.*

![ETL reshapes before loading and ELT after](../assets/diagram-etl-vs-elt.gif)

*ELT keeps a raw copy, so a fixed rule can be rerun.*

![Raw table to fact table joined with the user dimension](../assets/diagram-warehouse-star.gif)

*Facts hold the numbers and dimensions hold the names.*

![Rows left at each stage and total spend per user](../assets/fig-rows-and-spend.gif)

*Six raw rows become four daily rows and three users.*

<details><summary>The math (optional)</summary>

Six raw rows have one bad amount, so 5 rows are accepted. They fall into 4 groups of (user, day): ana on day one is 10.5 + 4.5 = 15, ana on day two is 4.5, bo on day two is 3, and cy on day two is 7.

Summing per user gives ana 19.5, bo 3 and cy 7. Both the SQL job and the Python job give these same 4 rows.

</details>

## Build It

Load the file untouched, tagged with a batch. Reloading a batch replaces it, so a rerun never duplicates rows.

```python
def load_raw(con, text, batch):
    con.execute("DELETE FROM raw_events WHERE batch = ?", (batch,))
    con.executemany("INSERT INTO raw_events VALUES (?, ?, ?, ?)", rows)
```

The transform is one SQL statement that rebuilds the totals from raw, so it can be rerun at any time.

```python
con.execute("DELETE FROM daily_spend")
con.execute("INSERT INTO daily_spend SELECT user, ts, SUM(CAST(amount AS REAL)) "
            "FROM raw_events WHERE CAST(amount AS REAL) > 0 GROUP BY user, ts")
```

`etl_python()` does the same job in Python, and `build_warehouse()` adds `dim_user` and `fact_spend`.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/04-data-engineering/03-pipelines-and-warehouses -q
python3 phases/04-data-engineering/03-pipelines-and-warehouses/code/main.py
```

## Use It

Production pipelines add a scheduler and a real warehouse, but the shape stays the same: raw, transform, serve. Compare `etl_python()` with the SQL result on the same file.

Sources: [SQLite documentation](https://www.sqlite.org/docs.html),
[Python sqlite3](https://docs.python.org/3/library/sqlite3.html).

## Ship It

`outputs/skill-rerunnable-pipeline.md` checks that a pipeline keeps raw data and survives a rerun.

## Exercises

1. Load a second batch named b2 with one new row, and predict the new totals.
2. Change the rule to reject amounts above 10, then rerun only `transform()`.
3. Add a `dim_day` table and describe what the fact table would point to.
