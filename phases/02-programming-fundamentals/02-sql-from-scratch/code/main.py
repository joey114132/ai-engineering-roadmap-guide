# 레슨 02/02: sqlite3 의 WHERE, JOIN, GROUP BY 를 파이썬 리스트로 직접 만들어 결과가 같은지 비교한다
import sqlite3

LABELS = [{"label_id": 1, "name": "positive"}, {"label_id": 2, "name": "negative"}, {"label_id": 3, "name": "neutral"}]
WORDS = [12, 31, 8, 25, 40, 15, 22, 35, 9, 18, 28, None, 14]  # words per review; one is missing
LABEL_OF = [1, 2, 1, 3, 2, 1, 3, 2, 1, 3, 2, 1, 9]  # the last review points at label 9, which does not exist
SAMPLES = [{"sid": i + 1, "words": w, "label_id": lab} for i, (w, lab) in enumerate(zip(WORDS, LABEL_OF))]
SQL = """SELECT l.name, COUNT(*), AVG(s.words) FROM samples s
JOIN labels l ON s.label_id = l.label_id GROUP BY l.name ORDER BY l.name"""


def load() -> sqlite3.Connection:
    """Put the same two tables into an in-memory SQL database."""
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE labels (label_id INTEGER PRIMARY KEY, name TEXT)")
    con.execute("CREATE TABLE samples (sid INTEGER PRIMARY KEY, words INTEGER, label_id INTEGER)")
    con.executemany("INSERT INTO labels VALUES (:label_id, :name)", LABELS)
    con.executemany("INSERT INTO samples VALUES (:sid, :words, :label_id)", SAMPLES)
    return con


def where(rows: list[dict], keep) -> list[dict]:
    """WHERE: keep the rows for which keep(row) is true."""
    return [r for r in rows if keep(r)]


def join(left: list[dict], right: list[dict], key: str, keep_left: bool = False) -> list[dict]:
    """JOIN ... ON left.key = right.key. Index the right table once, then look each left row up."""
    index: dict = {}
    for r in right:
        index.setdefault(r[key], []).append(r)
    out = []
    for row in left:
        matches = index.get(row[key], [])
        out += [{**row, **r} for r in matches]
        if not matches and keep_left:  # LEFT JOIN keeps the row and leaves the right columns empty
            out.append({**{c: None for r in right[:1] for c in r}, **row})
    return out


def group_stats(rows: list[dict], by: str, col: str) -> dict:
    """GROUP BY by, with COUNT(*) and AVG(col). AVG skips missing values, COUNT(*) does not."""
    groups: dict = {}
    for r in rows:
        groups.setdefault(r[by], []).append(r[col])
    return {k: (len(v), (sum(x for x in v if x is not None) / n if (n := sum(x is not None for x in v)) else None))
            for k, v in sorted(groups.items())}


if __name__ == "__main__":
    con = load()
    print("sql :", con.execute(SQL).fetchall())
    print("mine:", group_stats(join(SAMPLES, LABELS, "label_id"), "name", "words"))
