# 레슨 14/03: API 키를 해시로 저장해 401 과 403 을 가르고, sqlite 작업 큐의 임대와 재시도로 중간에 죽은 작업을 되살린다
import hashlib
import hmac
import secrets
import sqlite3

SCOPES = {"read": {"GET"}, "write": {"GET", "POST"}}
MAX_TRIES = 3


make_key = lambda: "sk-" + secrets.token_urlsafe(24)  # noqa: E731
hash_key = lambda key: hashlib.sha256(key.encode()).hexdigest()  # noqa: E731


def authorize(store: dict, method: str, key: str | None) -> int:
    """store maps hash -> scope. 401: no key or unknown key. 403: known key whose scope cannot use this method."""
    h = hash_key(key or "")
    scope = next((s for k, s in store.items() if key and hmac.compare_digest(k, h)), None)
    return 401 if scope is None else 200 if method in SCOPES[scope] else 403


def open_db(path) -> sqlite3.Connection:
    c = sqlite3.connect(path)
    c.execute("CREATE TABLE IF NOT EXISTS jobs(id INTEGER PRIMARY KEY, payload TEXT, state TEXT DEFAULT 'queued', lease REAL DEFAULT 0, tries INTEGER DEFAULT 0)")
    return c


def _do(c, sql, *args):
    cur = c.execute(sql, args)
    c.commit()
    return cur


def enqueue(c, payload: str) -> int:
    return _do(c, "INSERT INTO jobs(payload) VALUES(?)", payload).lastrowid


def claim(c, now: float, lease: float = 5.0):
    """Take the oldest queued job, or a running one whose lease ran out. shortcut: select then update suits one worker; several workers need one atomic UPDATE."""
    row = c.execute("SELECT id, payload, tries FROM jobs WHERE state='queued' OR (state='running' AND lease<=?) ORDER BY id LIMIT 1", (now,)).fetchone()
    if row is None:
        return None
    if row[2] >= MAX_TRIES:
        _do(c, "UPDATE jobs SET state='dead' WHERE id=?", row[0])
        return claim(c, now, lease)
    _do(c, "UPDATE jobs SET state='running', lease=?, tries=tries+1 WHERE id=?", now + lease, row[0])
    return row[0], row[1], row[2] + 1


def finish(c, job_id: int):
    _do(c, "UPDATE jobs SET state='done' WHERE id=?", job_id)


counts = lambda c: dict(c.execute("SELECT state, COUNT(*) FROM jobs GROUP BY state"))  # noqa: E731


def simulate(path, n: int = 6, crash_job: int = 3):
    """The worker dies while holding job 3. In memory the whole queue dies with it; in the database the lease runs out and job 3 is retried."""
    done_mem = next(i for i, j in enumerate(range(1, n + 1)) if j == crash_job)  # the in-memory queue dies with the worker
    c = open_db(path)
    for i in range(n):
        enqueue(c, f"job {i + 1}")
    now, crashed = 0.0, False
    while (job := claim(c, now)) is not None:
        if job[0] == crash_job and not crashed:
            crashed, now = True, now + 10
            c = open_db(path)  # the old connection is simply abandoned, as in a crash
            continue
        finish(c, job[0])
    return done_mem, counts(c), c.execute("SELECT tries FROM jobs WHERE id=?", (crash_job,)).fetchone()[0]


if __name__ == "__main__":
    import tempfile
    key = make_key()
    store = {hash_key(key): "read"}
    print("no key", authorize(store, "GET", None), "| right key", authorize(store, "GET", key), "| read key POST", authorize(store, "POST", key))
    with tempfile.TemporaryDirectory() as d:
        print("crash on job 3 of 6 (done in memory, database counts, tries of job 3):", simulate(d + "/q.db"))
