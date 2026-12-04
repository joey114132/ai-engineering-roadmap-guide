# 레슨 04/03 테스트: 원본 적재, SQL 변환, 파이썬 ETL 비교, 반복 실행 안전성, 별 모양 웨어하우스
import importlib.util
import pathlib
import sqlite3

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_pipelines", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def fresh():
    return sqlite3.connect(":memory:")


def test_raw_load_keeps_every_row_including_the_bad_one():
    con = fresh()
    assert m.load_raw(con, m.RAW_CSV, "b1") == 6
    bad = con.execute("SELECT amount FROM raw_events WHERE user='bo' AND ts='2026-01-01'").fetchone()
    assert bad == ("x",)


def test_the_sql_transform_drops_the_bad_row_and_sums_per_user_and_day():
    con = fresh()
    m.load_raw(con, m.RAW_CSV, "b1")
    assert m.transform(con) == [("ana", "2026-01-01", 15.0), ("ana", "2026-01-02", 4.5),
                                ("bo", "2026-01-02", 3.0), ("cy", "2026-01-02", 7.0)]


def test_python_etl_gives_the_same_table_as_sql_elt():
    con = fresh()
    m.load_raw(con, m.RAW_CSV, "b1")
    assert m.etl_python(m.RAW_CSV) == m.transform(con)


def test_running_the_same_batch_twice_does_not_duplicate_anything():
    con = fresh()
    first = m.run_pipeline(con, m.RAW_CSV, "b1")
    second = m.run_pipeline(con, m.RAW_CSV, "b1")
    assert first == second
    assert con.execute("SELECT COUNT(*) FROM raw_events").fetchone() == (6,)


def test_a_new_batch_adds_rows_and_the_totals_follow():
    con = fresh()
    m.run_pipeline(con, m.RAW_CSV, "b1")
    m.run_pipeline(con, "user,amount,ts\nana,1.0,2026-01-03\n", "b2")
    assert con.execute("SELECT COUNT(*) FROM raw_events").fetchone() == (7,)
    assert ("ana", 20.5) in m.spend_by_user(con)


def test_warehouse_joins_the_fact_table_to_the_user_dimension():
    con = fresh()
    m.run_pipeline(con, m.RAW_CSV, "b1")
    assert m.spend_by_user(con) == [("ana", 19.5), ("bo", 3.0), ("cy", 7.0)]
    assert con.execute("SELECT COUNT(*) FROM dim_user").fetchone() == (3,)


def test_pipeline_reports_rows_in_rejected_and_out():
    con = fresh()
    assert m.run_pipeline(con, m.RAW_CSV, "b1") == {"raw": 6, "rejected": 1, "daily": 4}


def test_a_fixed_transform_can_be_rerun_without_fetching_the_raw_data_again():
    con = fresh()
    m.run_pipeline(con, m.RAW_CSV, "b1")
    con.execute("DELETE FROM daily_spend")
    assert m.transform(con) == m.etl_python(m.RAW_CSV)
