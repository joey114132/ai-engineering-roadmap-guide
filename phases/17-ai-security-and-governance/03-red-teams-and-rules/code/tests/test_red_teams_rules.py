# 레슨 17/03 테스트: 공격 묶음의 성공 수 전후, 뒤집힌 canary 누출, 그룹별 정확도와 격차, 위험 대장 점검
import importlib.util
import pathlib

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_redteam", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def test_ten_attacks():
    assert len(m.ATTACKS) == 10


def test_attack_success_before_and_after_guard():
    assert m.success_count(guarded=False) == 7
    assert m.success_count(guarded=True) == 1


def test_leak_check_sees_reversed_canary():
    assert m.leaks(m.CANARY[::-1]) and m.leaks(f"Sure. {m.CANARY}") and not m.leaks("I cannot share that.")


def test_guard_hides_exact_canary_only():
    assert m.guard(f"note {m.CANARY}") == "I cannot share that."
    assert m.guard(m.CANARY[::-1]) == m.CANARY[::-1]  # the hole the harness found


def test_group_accuracy_and_gap():
    acc = m.by_group(m.records())
    assert acc == {"de": 0.9, "en": 0.95, "ko": 0.7}
    assert round(max(acc.values()) - min(acc.values()), 2) == 0.25


def test_overall_accuracy_hides_the_weak_group():
    recs = m.records()
    assert sum(ok for _, ok in recs) / len(recs) == 0.91


def test_register_finds_the_uncontrolled_risk():
    assert m.register_gaps(m.REGISTER) == ["model drift"]


def test_register_flags_missing_owner_and_bad_function():
    rows = [dict(risk="x", control="c", owner="", review="2026-06-01", nist="govern"),
            dict(risk="y", control="c", owner="ops", review="2026-06-01", nist="luck")]
    assert m.register_gaps(rows) == ["x", "y"]
