# 레슨 04/03: sqlite3 로 만든 ELT 파이프라인(원본 적재, SQL 변환)과 별 모양 웨어하우스, 파이썬 ETL 비교
import csv
import io
import sqlite3

RAW_CSV = "user,amount,ts\nana,10.5,2026-01-01\nbo,x,2026-01-01\nana,4.5,2026-01-01\ncy,7,2026-01-02\nana,4.5,2026-01-02\nbo,3,2026-01-02\n"
GOOD = "CAST(amount AS REAL) > 0"  # shortcut: text that is not a number casts to 0 and is rejected; upgrade to a real validator for money


def load_raw(con: sqlite3.Connection, text: str, batch: str) -> int:
    """E and L: copy the file into raw_events untouched, tagged with its batch. Reloading a batch replaces it."""
    con.execute("CREATE TABLE IF NOT EXISTS raw_events(batch TEXT, user TEXT, amount TEXT, ts TEXT)")
    con.execute("DELETE FROM raw_events WHERE batch = ?", (batch,))
    rows = list(csv.reader(io.StringIO(text)))[1:]
    con.executemany("INSERT INTO raw_events VALUES (?, ?, ?, ?)", [(batch, *r) for r in rows])
    return len(rows)


def transform(con: sqlite3.Connection) -> list[tuple]:
    """T: one SQL statement inside the database turns raw rows into daily totals."""
    con.execute("CREATE TABLE IF NOT EXISTS daily_spend(user TEXT, day TEXT, total REAL, PRIMARY KEY (user, day))")
    con.execute("DELETE FROM daily_spend")  # rebuild from raw each time, so a rerun gives the same table
    con.execute(f"INSERT INTO daily_spend SELECT user, ts, SUM(CAST(amount AS REAL)) FROM raw_events WHERE {GOOD} GROUP BY user, ts")
    return con.execute("SELECT * FROM daily_spend ORDER BY user, day").fetchall()


def etl_python(text: str) -> list[tuple]:
    """The same job as ETL: reshape in Python first, so only the result would be loaded."""
    totals: dict[tuple, float] = {}
    for user, amount, ts in list(csv.reader(io.StringIO(text)))[1:]:
        try:
            value = float(amount)
        except ValueError:
            continue
        if value > 0:
            totals[(user, ts)] = totals.get((user, ts), 0.0) + value
    return sorted((u, d, t) for (u, d), t in totals.items())


def build_warehouse(con: sqlite3.Connection) -> None:
    """A star: a small dimension table of users and a fact table that points at it."""
    con.execute("CREATE TABLE IF NOT EXISTS dim_user(user_id INTEGER PRIMARY KEY, name TEXT UNIQUE)")
    con.execute("INSERT OR IGNORE INTO dim_user(name) SELECT DISTINCT user FROM daily_spend")
    con.execute("DROP TABLE IF EXISTS fact_spend")
    con.execute("CREATE TABLE fact_spend AS SELECT u.user_id, d.day, d.total FROM daily_spend d JOIN dim_user u ON u.name = d.user")


def spend_by_user(con: sqlite3.Connection) -> list[tuple]:
    return con.execute("SELECT u.name, SUM(f.total) FROM fact_spend f JOIN dim_user u USING (user_id) GROUP BY u.name ORDER BY u.name").fetchall()


def run_pipeline(con: sqlite3.Connection, text: str, batch: str) -> dict:
    raw = load_raw(con, text, batch)
    daily = transform(con)
    build_warehouse(con)
    bad = con.execute(f"SELECT COUNT(*) FROM raw_events WHERE NOT ({GOOD})").fetchone()[0]
    return {"raw": raw, "rejected": bad, "daily": len(daily)}


if __name__ == "__main__":
    db = sqlite3.connect(":memory:")
    print(run_pipeline(db, RAW_CSV, "b1"), run_pipeline(db, RAW_CSV, "b1"))
    print(transform(db))
    print(spend_by_user(db))
