"""Render every lesson's code/clip.py (a matplotlib animation of the lesson's algorithm) to assets/clip.gif and clip.mp4.

Usage: python3 scripts/build_clips.py [fragment of a lesson path]
One render at a time across agents (file lock), at low CPU priority.
"""
import fcntl
import os
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
GIF_MAX = 1_500_000   # bytes: the gif plays inline on GitHub, keep a lesson page light


def main(only: str | None = None) -> int:
    bad = 0
    for script in sorted(ROOT.glob("phases/*/*/code/clip*.py")):
        if only and only not in str(script):
            continue
        d = script.parent.parent
        with open("/tmp/ai-course-clip.lock", "w") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            r = subprocess.run(["nice", "-n", "10", sys.executable, str(script)], capture_output=True, text=True,
                               cwd=script.parent, env={**os.environ, "MATPLOTLIBRC": str(ROOT / "scripts"), "MPLBACKEND": "Agg"})
        stem = script.stem
        gif, mp4 = d / "assets" / f"{stem}.gif", d / "assets" / f"{stem}.mp4"
        msg = r.stderr.strip()[-400:] if r.returncode else ""
        if not r.returncode and not (gif.exists() and mp4.exists()):
            msg = f"did not write assets/{stem}.gif and .mp4"
        elif not r.returncode and gif.stat().st_size > GIF_MAX:
            msg = f"{gif.name} is {gif.stat().st_size} bytes, cap {GIF_MAX}: fewer frames, smaller size or fewer colours"
        print(("FAIL " if msg else "ok   ") + str(script.relative_to(ROOT)) + (f"\n     {msg}" if msg else ""))
        bad += bool(msg)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else None))
