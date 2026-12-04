# Stage 04: Data engineering

This stage is about everything that happens to data before a model sees it: collecting it, cleaning it, reshaping it, moving it into storage and turning it into features. It uses the pandas and SQL skills from stages 02 and 03. It comes before stage 05 because the best algorithm cannot rescue data that is wrong, leaky or badly shaped, and most real AI projects spend more time here than on modelling.

**Before you start:** stage 02 (SQL, Python) and stage 03 (pandas, scikit-learn basics).
**Rough effort:** about 3 to 5 weeks part-time (rough).

## Data collection

**What it is.** Data collection means getting raw data from where it lives: files, databases, public APIs, web pages or sensors. For web pages you fetch HTML and parse it. For APIs you send HTTP requests and read JSON. Both need rules about rate limits, permission and what you store.
**Why it matters.** Your model can only learn what your dataset contains. How you sample, and whether you are allowed to collect the data at all, shape every result and your legal exposure.
**Do this.** Write a polite fetch function that checks `robots.txt`, identifies itself, waits between requests and times out. Test the parsing half offline on a snippet of HTML.

```python
import time
from urllib import robotparser
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup

UA = "roadmap-learner/0.1 (you@example.com)"

def polite_get(url, delay=1.0):
    rp = robotparser.RobotFileParser(urljoin(url, "/robots.txt"))
    rp.read()
    if not rp.can_fetch(UA, url):
        raise PermissionError(f"robots.txt disallows {url}")
    time.sleep(delay)
    r = requests.get(url, headers={"User-Agent": UA}, timeout=10)
    r.raise_for_status()
    return r.text

def titles(html):
    soup = BeautifulSoup(html, "html.parser")
    return [a.get_text(strip=True) for a in soup.select("h2 a")]

print(titles('<h2><a href="/1">One</a></h2><h2><a href="/2"> Two </a></h2>'))
```

**Tick it when** the last line prints `['One', 'Two']` and your fetcher refuses a path that a site's `robots.txt` disallows. Use your own contact address.
**Read:** [RFC 9309, the Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309) and [Beautiful Soup documentation](https://www.crummy.com/software/BeautifulSoup/bs4/doc/).

## Data cleaning

**What it is.** Cleaning fixes what is wrong in raw data: duplicate rows, missing values, wrong types, inconsistent spellings and impossible values. A clean table is "tidy", with one variable per column and one observation per row.
**Why it matters.** Models learn bugs in the data as faithfully as they learn signal. A single column where `-1` secretly means "missing" can quietly wreck a result.
**Do this.** Clean a small messy table: drop duplicates, turn text into numbers, mark impossible ages as missing and normalise city names. Then count the missing values left.

```python
import pandas as pd
df = pd.DataFrame({
    "id": [1, 2, 2, 3, 4],
    "age": ["34", "n/a", "n/a", "29", "410"],
    "city": [" Seoul", "busan", "busan", "SEOUL ", None],
})
df = df.drop_duplicates()
df["age"] = pd.to_numeric(df["age"], errors="coerce")
df["age"] = df["age"].where(df["age"].between(0, 120))
df["city"] = df["city"].str.strip().str.title()
print(df)
print(df.isna().sum())
```

**Tick it when** you have four rows, two missing ages and one missing city, and you can justify each decision (drop, mark missing or fill) rather than only the code.
**Read:** [pandas, working with missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html) and [Tidy Data by Hadley Wickham](https://www.jstatsoft.org/article/view/v059i10).

## Data preprocessing

**What it is.** Preprocessing turns cleaned data into the numbers a model can use: filling missing values, scaling numeric columns, encoding categories as numbers and splitting into train and test sets. Each step learns something from the data, such as a mean or a category list.
**Why it matters.** If those statistics are learned from the test set, scores look better than they will be in production. This mistake, called data leakage, is among the most common in the field.
**Do this.** Build a `ColumnTransformer` that imputes and scales a numeric column and imputes and one-hot encodes a text column. Fit it on a training split only, then transform the test split.

```python
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

df = pd.DataFrame({
    "age": [34, np.nan, 29, 41, 52, 38, 45, 31],
    "city": ["Seoul", "Busan", np.nan, "Seoul", "Busan", "Seoul", "Daegu", "Seoul"],
    "y": [0, 1, 0, 1, 1, 0, 1, 0],
})
Xtr, Xte, ytr, yte = train_test_split(df[["age", "city"]], df["y"], test_size=0.25, random_state=0)
pre = ColumnTransformer([
    ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), ["age"]),
    ("cat", make_pipeline(SimpleImputer(strategy="most_frequent"),
                          OneHotEncoder(handle_unknown="ignore")), ["city"]),
])
print(pre.fit_transform(Xtr).shape, pre.transform(Xte).shape)
```

**Tick it when** both shapes print with the same number of columns and you can name which numbers in `pre` were learned from `Xtr` only.
**Read:** [scikit-learn, preprocessing data](https://scikit-learn.org/stable/modules/preprocessing.html) and [Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html).

## ETL & ELT pipelines

**What it is.** ETL means extract, transform, load: pull data from a source, reshape it in code, then write it to storage. ELT loads the raw data first and transforms it inside the database using SQL. A pipeline is the repeatable, scheduled version, and a good one can run twice without duplicating rows.
**Why it matters.** Training data has to be refreshed, not built once by hand. Keeping the raw load separate from the transform means you can fix a transform bug without fetching everything again.
**Do this.** Do an ELT on a tiny CSV: load the raw text into SQLite untouched, then build a cleaned summary table with one SQL statement. Redo the same job as ETL in Python and compare.

```python
import csv, io, sqlite3
raw = "user,amount,ts\nana,10.5,2026-01-01\nbo,x,2026-01-01\nana,4.5,2026-01-02\n"
con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE raw_events(user TEXT, amount TEXT, ts TEXT)")
rows = list(csv.reader(io.StringIO(raw)))[1:]
con.executemany("INSERT INTO raw_events VALUES (?, ?, ?)", rows)
con.execute("""
CREATE TABLE daily_spend AS
SELECT user, ts AS day, SUM(CAST(amount AS REAL)) AS total
FROM raw_events WHERE CAST(amount AS REAL) > 0
GROUP BY user, ts
""")
print(con.execute("SELECT * FROM daily_spend ORDER BY day").fetchall())
```

**Tick it when** the bad `x` row is gone from `daily_spend` but still present in `raw_events`, and re-running your script twice leaves the same row counts.
**Read:** [Apache Airflow documentation](https://airflow.apache.org/docs/apache-airflow/stable/index.html) and [the sqlite3 module](https://docs.python.org/3/library/sqlite3.html).

## Data warehousing

**What it is.** A data warehouse is a database built for analysis rather than for running an application. A common design is a star schema: a central fact table of events or measurements, joined to small dimension tables that describe who, what and when. Columnar engines such as DuckDB scan big tables quickly.
**Why it matters.** Evaluation results, user events and labels all pile up over time. A tidy warehouse lets you answer "which model version did best on which slice last month" with one query instead of a spreadsheet hunt.
**Do this.** Build a small star schema for model evaluations, with facts joined to a model dimension and a dataset dimension, then query accuracy by model family and dataset.

```python
import sqlite3
con = sqlite3.connect(":memory:")
con.executescript("""
CREATE TABLE dim_model(model_id INTEGER PRIMARY KEY, name TEXT, family TEXT);
CREATE TABLE dim_dataset(dataset_id INTEGER PRIMARY KEY, name TEXT);
CREATE TABLE fact_eval(model_id INT, dataset_id INT, acc REAL, latency_ms REAL);
INSERT INTO dim_model VALUES (1, 'small', 'cnn'), (2, 'large', 'cnn'), (3, 'base', 'vit');
INSERT INTO dim_dataset VALUES (1, 'cifar'), (2, 'imagenet');
INSERT INTO fact_eval VALUES (1,1,0.88,4.0),(2,1,0.93,11.0),(3,1,0.95,15.0),
                             (1,2,0.61,4.0),(2,2,0.72,11.0),(3,2,0.79,15.0);
""")
query = """
SELECT m.family, d.name AS dataset, ROUND(AVG(f.acc), 3) AS mean_acc
FROM fact_eval f
JOIN dim_model m ON m.model_id = f.model_id
JOIN dim_dataset d ON d.dataset_id = f.dataset_id
GROUP BY m.family, d.name ORDER BY m.family, d.name
"""
for row in con.execute(query):
    print(row)
```

**Tick it when** four rows print, and you can say which table holds measurements and which holds descriptions. Then load the same three tables into DuckDB and rerun the query there.
**Read:** [DuckDB documentation](https://duckdb.org/docs/stable/).

## Feature engineering

**What it is.** Feature engineering builds new input columns that make the pattern easier for a model to see: ratios, counts over time windows, date parts, text statistics and interactions. Cyclical values such as hour of day are encoded with sine and cosine so that 23 and 0 end up close.
**Why it matters.** For tabular data, good features often beat a fancier model. They are also where your knowledge of the problem enters the pipeline.
**Do this.** Take a few transactions and add date parts, a weekend flag, an amount per item, a log of the amount and a cyclical hour encoding.

```python
import numpy as np
import pandas as pd
df = pd.DataFrame({
    "ts": pd.to_datetime(["2026-01-03 08:15", "2026-01-04 23:40", "2026-01-09 12:00"]),
    "amount": [12.0, 250.0, 3.5],
    "n_items": [2, 5, 1],
})
df["hour"] = df["ts"].dt.hour
df["is_weekend"] = df["ts"].dt.dayofweek >= 5
df["amount_per_item"] = df["amount"] / df["n_items"]
df["log_amount"] = np.log1p(df["amount"])
df["hour_sin"] = np.sin(2 * np.pi * df["hour"] / 24)
df["hour_cos"] = np.cos(2 * np.pi * df["hour"] / 24)
print(df.drop(columns="ts").round(3))
```

**Tick it when** the first two rows are flagged as weekend, and you can name one feature here that would leak the label if the label were "amount is large".
**Read:** [Feature Engineering and Selection](http://www.feat.engineering/) and [scikit-learn, feature extraction](https://scikit-learn.org/stable/modules/feature_extraction.html).

## Stage project

Build a small, re-runnable data pipeline that ends in a feature table.

1. Pick a raw source. Use a public CSV you are allowed to use, or generate 10,000 fake orders with a script, including some duplicates, missing values and bad rows.
2. Write `extract.py` to save the raw file unchanged into a dated folder, and load it into a `raw_orders` table in SQLite or DuckDB.
3. Clean it with pandas or SQL, and write quality checks that fail loudly: no duplicate ids, no negative amounts, row count within a range.
4. Model it as a star schema with one fact table and at least two dimensions, and write a feature table with at least six engineered columns.
5. Wrap the steps in one `pipeline.py` that logs row counts at each stage, and schedule it with cron or run it twice by hand.

Done when running `pipeline.py` twice gives identical table row counts, a deliberately corrupted input stops the run at a quality check, and the feature table loads straight into a scikit-learn pipeline.
