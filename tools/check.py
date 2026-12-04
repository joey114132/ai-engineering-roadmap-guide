"""Check that every stage file has all its topics with the fixed labels, and that links answer 200.

Usage: python3 tools/check.py [--links]
"""
import re, sys, pathlib, urllib.request, concurrent.futures as cf

ROOT = pathlib.Path(__file__).resolve().parent.parent
LABELS = ["**What it is.**", "**Why it matters.**", "**Tick it when**", "**Read:**"]
STAGES = [l.split(" | ") for l in (ROOT / "tools/stages.txt").read_text().splitlines() if l.strip()]


def sections(text):
    return {m.group(1).strip(): m.group(2) for m in re.finditer(r"^## (.+?)\n(.*?)(?=^## |\Z)", text, re.M | re.S)}


def check_structure():
    errs = []
    for n, (fname, name, topics) in enumerate(STAGES, 1):
        p = ROOT / "stages" / fname
        if not p.exists():
            errs.append(f"{fname}: missing"); continue
        t = p.read_text()
        if not t.startswith(f"# Stage {n:02d}: {name}"):
            errs.append(f"{fname}: title should be '# Stage {n:02d}: {name}'")
        secs = sections(t)
        for topic in topics.split("; "):
            body = secs.get(topic)
            if body is None:
                errs.append(f"{fname}: no section '## {topic}'"); continue
            for lab in LABELS:
                if lab not in body:
                    errs.append(f"{fname}: '{topic}' lacks {lab}")
        if "Stage project" not in secs:
            errs.append(f"{fname}: no '## Stage project'")
    return errs


def status(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception as e:
        return type(e).__name__


def check_links():
    # links in prose only: URLs inside ``` code samples are example endpoints (localhost and the like)
    prose = (re.sub(r"```.*?```", "", p.read_text(), flags=re.S) for p in ROOT.rglob("*.md"))
    urls = sorted({u.rstrip(").,") for t in prose for u in re.findall(r"https?://[^\s)>\]\"']+", t)})
    with cf.ThreadPoolExecutor(8) as ex:
        res = dict(zip(urls, ex.map(status, urls)))
    # shortcut: some sites (ACM, x.com) refuse scripts; a 403 there is reported, not hidden
    return [f"{code} {u}" for u, code in res.items() if code != 200], len(urls)


if __name__ == "__main__":
    errs = check_structure()
    print("\n".join(errs) or f"structure ok: {len(STAGES)} stages")
    bad = []
    if "--links" in sys.argv:
        bad, n = check_links()
        print("\n".join(bad) or f"links ok: {n}")
    sys.exit(1 if errs or bad else 0)
