# 레슨 18/03 테스트: 폴더를 벗어나는 경로 거절, 고정 테스트 명령과 timeout, 시도 횟수별 통과 수
import importlib.util
import pathlib

import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_coder", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


@pytest.fixture
def box(tmp_path):
    return m.Sandbox(tmp_path)


def test_write_then_read_inside_the_folder(box):
    box.write_file("a.py", "x = 1")
    assert box.read_file("a.py") == "x = 1" and box.list_files() == ["a.py"]


@pytest.mark.parametrize("bad", ["../evil.txt", "/tmp/evil.txt", "sub/../../evil.txt"])
def test_paths_that_leave_the_folder_are_refused(box, bad):
    with pytest.raises(PermissionError):
        box.write_file(bad, "no")


def test_tests_fail_on_the_bug_and_pass_on_the_fix(tmp_path):
    buggy, test, patches = m.TASKS["add"]
    (tmp_path / "solution.py").write_text(buggy)
    (tmp_path / "test_solution.py").write_text(m.IMPORT + test)
    assert not m.run_tests(tmp_path)[0]
    (tmp_path / "solution.py").write_text(patches[0])
    assert m.run_tests(tmp_path)[0]


def test_a_hanging_solution_times_out(tmp_path):
    (tmp_path / "solution.py").write_text("while True:\n    pass\n")
    (tmp_path / "test_solution.py").write_text("import solution\n")
    assert m.run_tests(tmp_path, timeout=2) == (False, "timeout")


def test_loop_stops_when_tests_pass():
    assert m.solve("add") == [True] and m.solve("is_even") == [False, True]


def test_median_never_passes_in_three_attempts():
    assert m.solve("median") == [False, False, False]


def test_pass_rates():
    runs = m.run_all()
    assert sum(r[0] for r in runs.values()) == 3 and sum(any(r) for r in runs.values()) == 5 and len(runs) == 6
