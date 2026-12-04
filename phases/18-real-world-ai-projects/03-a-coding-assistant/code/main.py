# 레슨 18/03: 복사본 폴더 안에서만 쓰는 파일 도구와 고정 테스트 명령으로 버그를 고치는 코딩 도우미 루프 (가짜 모델은 패치 대본을 재생한다)
import pathlib
import subprocess
import sys
import tempfile

IMPORT = "from solution import *\n"
TASKS = {  # name: (buggy solution.py, test_solution.py, patches the stand-in model will try in order)
    "add": ("def add(a, b):\n    return a - b\n", "def test_add():\n    assert add(2, 3) == 5\n",
            ["def add(a, b):\n    return a + b\n"]),
    "is_even": ("def is_even(n):\n    return n % 2 == 1\n", "def test_even():\n    assert is_even(4) and not is_even(7)\n",
                ["def is_even(n):\n    return n % 2 != 0\n", "def is_even(n):\n    return n % 2 == 0\n"]),
    "clamp": ("def clamp(x, lo, hi):\n    return max(lo, x)\n", "def test_clamp():\n    assert clamp(9, 0, 5) == 5 and clamp(-1, 0, 5) == 0\n",
              ["def clamp(x, lo, hi):\n    return min(hi, x)\n", "def clamp(x, lo, hi):\n    return max(hi, min(lo, x))\n",
               "def clamp(x, lo, hi):\n    return max(lo, min(hi, x))\n"]),
    "first_word": ("def first_word(s):\n    return s.split(' ')[1]\n", "def test_first():\n    assert first_word('big red fox') == 'big'\n",
                   ["def first_word(s):\n    return s.split(' ')[0]\n"]),
    "vowels": ("def vowels(s):\n    return sum(c in 'aeiou' for c in s)\n", "def test_vowels():\n    assert vowels('Apple') == 2\n",
               ["def vowels(s):\n    return sum(c in 'aeiou' for c in s.lower())\n"]),
    "median": ("def median(xs):\n    return xs[len(xs) // 2]\n", "def test_median():\n    assert median([4, 1, 3]) == 3\n",
               ["def median(xs):\n    return sorted(xs)[0]\n", "def median(xs):\n    return sum(xs) / len(xs)\n", "def median(xs):\n    return max(xs)\n"]),
}


class Sandbox:
    """The only files the model can touch: one task folder copy. Any path that leaves it is refused."""

    def __init__(self, root: pathlib.Path):
        self.root = root.resolve()

    def path(self, rel: str) -> pathlib.Path:
        p = (self.root / rel).resolve()
        if not p.is_relative_to(self.root):
            raise PermissionError(f"path leaves the task folder: {rel}")
        return p

    def list_files(self) -> list[str]:
        return sorted(p.name for p in self.root.iterdir())

    def read_file(self, rel: str) -> str:
        return self.path(rel).read_text()

    def write_file(self, rel: str, text: str) -> None:
        self.path(rel).write_text(text)


def run_tests(root: pathlib.Path, timeout: int = 30) -> tuple[bool, str]:
    """A fixed command with a timeout. The model cannot choose it."""
    try:
        # -B: a patch rewritten within one second keeps its size and mtime, so a cached .pyc would run the old code
        p = subprocess.run([sys.executable, "-B", "-m", "pytest", "-x", "-q", "-p", "no:cacheprovider"], cwd=root, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return False, "timeout"
    return p.returncode == 0, (p.stdout + p.stderr)[-2000:]


def solve(name: str, max_attempts: int = 3) -> list[bool]:
    """Write the task folder, then loop: apply the next patch, run the tests, stop when they pass."""
    buggy, test, patches = TASKS[name]
    results = []
    with tempfile.TemporaryDirectory() as d:
        box = Sandbox(pathlib.Path(d))
        box.write_file("solution.py", buggy)
        box.write_file("test_solution.py", IMPORT + test)
        for attempt in range(max_attempts):
            box.write_file("solution.py", patches[min(attempt, len(patches) - 1)])
            ok, _ = run_tests(box.root)
            results.append(ok)
            if ok:
                break
    return results


def run_all() -> dict[str, list[bool]]:
    return {name: solve(name) for name in TASKS}


if __name__ == "__main__":
    runs = run_all()
    print({k: v for k, v in runs.items()})
    print("pass@1", sum(r[0] for r in runs.values()), "pass@3", sum(any(r) for r in runs.values()), "of", len(runs))
