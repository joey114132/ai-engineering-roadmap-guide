# 레슨 16/03 테스트: 요청량 곡선, 인스턴스 수 올림, 고정 크기의 비용과 놓친 요청, 자동 확장의 시차, 예약 손익분기
import importlib.util
import pathlib

import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_sizing_cloud", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

D = m.demand()


def test_demand_is_quiet_at_night_and_peaks_at_noon():
    assert len(D) == 24 and min(D) == 100 and max(D) == 500 and D.index(500) == 12
    assert D[3] == D[20] == 100


def test_instances_round_up_never_down():
    assert m.need(100) == 2 and m.need(101) == 3 and m.need(500) == 10 and m.need(100, 1.2) == 3


def test_fixed_at_peak_drops_nothing_but_pays_all_day():
    r = m.fixed(D, 10)
    assert r["dropped"] == 0 and r["cost"] == 10 * 24 * m.ON_DEMAND


def test_fixed_at_average_is_cheaper_but_drops_a_quarter_of_the_requests():
    r = m.fixed(D, m.need(sum(D) / 24))
    assert r["cost"] == 120 and round(r["share"], 3) == 0.272


def test_autoscale_follows_the_load_but_runs_one_hour_behind():
    r = m.autoscale(D)
    assert r["counts"][7] == 3 < m.need(D[7])  # hour 7 sized from hour 6 and the demand has jumped
    assert 0 < r["dropped"] and r["share"] < 0.02


def test_autoscale_is_cheaper_than_peak_and_more_headroom_trades_cost_for_drops():
    tight, loose = m.autoscale(D, 1.0), m.autoscale(D, 1.5)
    assert tight["cost"] < m.autoscale(D)["cost"] < loose["cost"] < m.fixed(D, 10)["cost"]
    assert tight["dropped"] > m.autoscale(D)["dropped"] > loose["dropped"]


def test_reserving_the_always_on_base_cuts_the_bill_without_changing_drops():
    plain, mixed = m.autoscale(D), m.autoscale(D, reserved=2)
    assert mixed["dropped"] == plain["dropped"] and mixed["cost"] == pytest.approx(123.8)


def test_reserving_the_peak_costs_more_than_autoscaling_by_the_hour():
    assert 10 * 24 * m.RESERVED > m.autoscale(D)["cost"]


def test_reserved_pays_off_only_above_the_breakeven_share_of_the_day():
    b = m.breakeven()
    assert b == pytest.approx(0.6)
    hours = lambda frac: 24 * frac  # noqa: E731
    assert 24 * m.RESERVED < hours(0.7) * m.ON_DEMAND and 24 * m.RESERVED > hours(0.5) * m.ON_DEMAND


def test_the_numbers_quoted_in_the_lesson():
    rows = {"peak": m.fixed(D, 10), "avg": m.fixed(D, 5), "auto": m.autoscale(D), "mix": m.autoscale(D, reserved=2)}
    assert [round(r["cost"], 1) for r in rows.values()] == [240.0, 120.0, 143.0, 123.8]
    assert [round(r["share"] * 100, 1) for r in rows.values()] == [0.0, 27.2, 1.9, 1.9]
