# 레슨 02/03 테스트: git 과 같은 blob 해시, 커밋 사슬, 옛 커밋을 고치면 뒤의 모든 id 가 바뀌는 것, 셸 파이프와의 일치
import importlib.util
import pathlib
import shutil
import subprocess

import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_git", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

HIST = [({"a.txt": "one\n"}, "init"), ({"a.txt": "one\n", "b.txt": "two\n"}, "add b"), ({"a.txt": "three\n", "b.txt": "two\n"}, "edit a")]


def test_blob_id_matches_the_known_git_value_for_hello():
    assert m.blob_id(b"hello\n") == "ce013625030ba8dba906f756967f9e9ca394464a"


@pytest.mark.skipif(shutil.which("git") is None, reason="git is not installed")
def test_blob_id_matches_the_real_git_hash_object():
    for data in (b"", b"hello", b"line1\nline2\n", "한글\n".encode()):
        real = subprocess.run(["git", "hash-object", "--stdin"], input=data, capture_output=True, check=True).stdout.decode().strip()
        assert m.blob_id(data) == real


def test_one_changed_character_flips_about_half_of_the_hash_bits():
    a, b = m.blob_id(b"model v1\n"), m.blob_id(b"model v2\n")
    assert a != b and 50 <= m.bits_differ(a, b) <= 110 and m.blob_id(b"model v1\n") == a


def test_commits_chain_back_through_their_parents():
    ids = m.replay(HIST)
    repo = m.Repo()
    for files, msg in HIST:
        repo.commit(files, msg)
    assert repo.log() == ids[::-1] and repo.objects[ids[1]]["parent"] == ids[0] and repo.objects[ids[0]]["parent"] is None


def test_rewriting_the_first_commit_changes_every_later_id_but_rewriting_the_last_only_the_last():
    base = m.replay(HIST)
    first = m.replay([({"a.txt": "ONE\n"}, "init")] + HIST[1:])
    last = m.replay(HIST[:-1] + [({"a.txt": "three!\n", "b.txt": "two\n"}, "edit a")])
    assert all(x != y for x, y in zip(base, first))
    assert base[:2] == last[:2] and base[2] != last[2]


def test_checkout_restores_the_files_of_a_commit_and_diff_names_what_changed():
    repo = m.Repo()
    ids = [repo.commit(f, msg) for f, msg in HIST]
    assert repo.checkout(ids[1]) == HIST[1][0]
    assert repo.diff(ids[1], ids[2]) == ["a.txt"] and repo.diff(ids[0], ids[1]) == ["b.txt"]


def test_a_file_that_did_not_change_is_stored_once():
    repo = m.Repo()
    for f, msg in HIST:
        repo.commit(f, msg)
    assert sum(1 for o in repo.objects.values() if "content" in o) == 3  # "one", "two" and "three" each once, although "one" is in two commits


def test_grep_and_uniq_count_match_the_real_shell_pipeline():
    lines = ["b", "a", "b", "c", "b"]
    assert m.uniq_count(lines) == [(1, "a"), (3, "b"), (1, "c")]
    assert m.grep(["error x", "ok", "error y"], "error") == ["error x", "error y"]
    if shutil.which("sh"):
        out = subprocess.run("sort | uniq -c", shell=True, input="\n".join(lines) + "\n", capture_output=True, text=True).stdout
        assert [tuple(l.split()) for l in out.splitlines()] == [(str(n), w) for n, w in m.uniq_count(lines)]
