# glossary.json과 GLOSSARY.md 생성기를 검사한다: id와 용어가 유일하고 모든 용어가 레슨에 나오며 파일이 생성기와 같다.
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import build_glossary as g  # noqa: E402
import build_glossary_json as gj  # noqa: E402

DATA = json.loads((ROOT / "scripts" / "glossary.json").read_text())


def test_ids_terms_and_matches_are_unique():
    for key in ("id", "term"):
        vals = [t[key].lower() for t in DATA]
        assert len(vals) == len(set(vals)), key
    words = [m.lower() for t in DATA for m in t["match"]]
    assert len(words) == len(set(words))
    assert all(t["match"][0] == t["term"] and t["en"] and t["ko"] for t in DATA)


def test_every_term_is_defined_by_a_lesson():
    en = {n.lower() for _, rows in [("en", g.collect("en"))] for n, *_ in rows}
    ko = [d.read_text() for d in ROOT.glob("phases/*/*/docs/ko.md")]
    for t in DATA:
        assert t["term"].lower() in en, t["term"]
        for m in t["match"]:
            if not m.isascii():
                assert any(m in doc for doc in ko), m


def test_file_matches_builder():
    assert gj.build() == DATA


def test_first_lesson_wins_and_sorted(tmp_path, monkeypatch):
    for ph, ls, body in [("00-a", "01-x", "- **Zeta**: last.\n- **alpha**: first def."),
                         ("01-b", "02-y", "- **Alpha**: second def.")]:
        d = tmp_path / "phases" / ph / ls / "docs"
        d.mkdir(parents=True)
        (d / "en.md").write_text(f"# T\n\n## Key Terms\n\n{body}\n\n## The Problem\n\nx\n")
    monkeypatch.setattr(g, "ROOT", tmp_path)
    rows = [l for l in g.render("en").splitlines() if l.startswith("| **")]
    assert rows[0].startswith("| **alpha** | first def. | [00-01](phases/00-a/01-x/docs/en.md)")
    assert rows[1].startswith("| **Zeta**")
    assert len(rows) == 2
