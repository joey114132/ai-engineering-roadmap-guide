# 레슨 02/02 테스트: 직접 만든 where, join, group 이 sqlite3 의 SELECT 결과와 같은지, NULL 과 짝 없는 행 처리
import importlib.util
import pathlib

import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_sql", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


@pytest.fixture
def db():
    con = m.load()
    yield con
    con.close()


def test_where_keeps_matching_rows_and_a_missing_value_never_matches(db):
    mine = m.where(m.SAMPLES, lambda r: r["words"] is not None and r["words"] > 20)
    theirs = db.execute("SELECT sid FROM samples WHERE words > 20 ORDER BY sid").fetchall()
    assert [r["sid"] for r in mine] == [t[0] for t in theirs] and len(mine) == 6


def test_inner_join_drops_the_sample_whose_label_does_not_exist(db):
    mine = m.join(m.SAMPLES, m.LABELS, "label_id")
    theirs = db.execute("SELECT COUNT(*) FROM samples s JOIN labels l ON s.label_id = l.label_id").fetchone()[0]
    assert len(mine) == theirs == 12 and 13 not in [r["sid"] for r in mine]


def test_left_join_keeps_it_with_an_empty_name(db):
    mine = m.join(m.SAMPLES, m.LABELS, "label_id", keep_left=True)
    theirs = db.execute("SELECT COUNT(*) FROM samples s LEFT JOIN labels l ON s.label_id = l.label_id").fetchone()[0]
    assert len(mine) == theirs == 13
    assert [r["name"] for r in mine if r["sid"] == 13] == [None]


def test_group_matches_sql_group_by_count_and_average(db):
    rows = db.execute(m.SQL).fetchall()
    mine = m.group_stats(m.join(m.SAMPLES, m.LABELS, "label_id"), "name", "words")
    assert [(r[0], r[1], round(r[2], 6)) for r in rows] == [(k, n, round(a, 6)) for k, (n, a) in mine.items()]


def test_count_star_counts_rows_but_average_skips_missing_values(db):
    stats = m.group_stats(m.join(m.SAMPLES, m.LABELS, "label_id"), "name", "words")
    assert stats["positive"] == (5, 11.0) and stats["negative"] == (4, 33.5)
    assert db.execute("SELECT COUNT(*), COUNT(words) FROM samples WHERE label_id = 1").fetchone() == (5, 4)


def test_join_uses_a_lookup_table_so_it_does_not_compare_every_pair():
    seen = []
    labels = [dict(r) for r in m.LABELS]

    class Spy(dict):
        def __getitem__(self, k):
            seen.append(k)
            return super().__getitem__(k)

    rows = [Spy(r) for r in m.SAMPLES]
    m.join(rows, labels, "label_id")
    assert len(seen) <= len(rows) * 2  # about one read of the key per sample, not samples times labels


def test_the_sql_text_runs_and_orders_by_name(db):
    names = [r[0] for r in db.execute(m.SQL)]
    assert names == sorted(names) == ["negative", "neutral", "positive"]
