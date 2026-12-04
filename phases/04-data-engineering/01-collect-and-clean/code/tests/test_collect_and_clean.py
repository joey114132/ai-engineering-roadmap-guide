# 레슨 04/01 테스트: 수집 규칙(robots.txt, HTML 파싱)과 정리 단계(중복, 숫자, 범위, 철자)
import importlib.util
import pathlib

import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_collect_clean", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def test_titles_are_read_from_html_without_a_network():
    html = '<h2><a href="/1">One</a></h2><h2><a href="/2"> Two </a></h2><p><a href="/x">skip</a></p>'
    assert m.titles(html) == ["One", "Two"]


def test_robots_rules_decide_which_paths_a_fetcher_may_visit():
    rules = "User-agent: *\nDisallow: /private/\n"
    assert m.can_fetch(rules, "https://site.test/blog/1")
    assert not m.can_fetch(rules, "https://site.test/private/data")


def test_identical_rows_are_dropped_and_the_first_one_stays():
    out = m.drop_duplicates(m.RAW)
    assert len(m.RAW) == 6 and len(out) == 5
    assert [r["id"] for r in out] == [1, 2, 3, 4, 5]


def test_text_that_is_not_a_number_becomes_missing_not_zero():
    assert m.to_number("34") == 34.0
    assert m.to_number("n/a") is None and m.to_number("") is None


def test_impossible_ages_are_marked_missing():
    assert m.valid_age(410.0) is None and m.valid_age(-1.0) is None
    assert m.valid_age(29.0) == 29.0


def test_city_spellings_collapse_to_two_names():
    assert m.metrics(m.RAW)["spellings"] == 4
    assert m.metrics(m.clean(m.RAW))["spellings"] == 2
    assert m.tidy_city(" SEOUL ") == "Seoul" and m.tidy_city(None) is None


def test_cleaning_shows_the_missing_values_that_were_hiding():
    assert m.metrics(m.RAW)["missing_ages"] == 0  # "n/a" is just text until it is parsed
    done = m.metrics(m.clean(m.RAW))
    assert done["missing_ages"] == 3 and done["missing_cities"] == 1 and done["rows"] == 5


def test_cleaning_is_repeatable_and_leaves_the_input_alone():
    before = [dict(r) for r in m.RAW]
    once = m.clean(m.RAW)
    assert m.RAW == before
    assert m.clean(once) == once


def test_stages_walk_from_raw_to_clean_one_step_at_a_time():
    st = m.stages(m.RAW)
    assert len(st) == 5 and st[0] == m.RAW and st[-1] == m.clean(m.RAW)
    assert [m.metrics(s)["rows"] for s in st] == [6, 5, 5, 5, 5]
