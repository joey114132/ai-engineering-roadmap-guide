# assets/cover.jpg 가 있는 레슨의 en/ko 문서에 표지 그림과 캡션을 Type 줄 바로 아래 넣는다(이미 있으면 건너뜀).
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TYPE = re.compile(r"^\*\*(?:Type|유형):\*\*.*$", re.M)
CAPTION = {"en": "*AI-generated illustration (Z-Image Turbo)*", "ko": "*AI로 만든 그림 (Z-Image Turbo)*"}
ALT = {"en": "Cover illustration for {t}", "ko": "{t} 표지 그림"}

n = 0
for lesson in sorted((ROOT / "phases").glob("*/*/")):
    if not (lesson / "assets/cover.jpg").exists():
        continue
    for lang in ("en", "ko"):
        f = lesson / "docs" / f"{lang}.md"
        t = f.read_text(encoding="utf-8")
        if "../assets/cover.jpg" in t:
            continue
        title = t.splitlines()[0][2:].strip()
        m = TYPE.search(t)
        block = f"\n\n![{ALT[lang].format(t=title)}](../assets/cover.jpg)\n\n{CAPTION[lang]}"
        f.write_text(t[: m.end()] + block + t[m.end():], encoding="utf-8")
        n += 1
print("inserted", n)
