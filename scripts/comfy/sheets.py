# 표지 검수용 접촉 시트(8장씩, 4x2). 번호와 레슨 경로를 표 파일에 같이 적는다.
import sys
from pathlib import Path
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parents[2]
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
covers = sorted(ROOT.glob("phases/*/*/assets/cover.jpg"))
index = []
for s in range(0, len(covers), 8):
    sheet = Image.new("RGB", (4 * 480, 2 * 290), "white")
    d = ImageDraw.Draw(sheet)
    for k, p in enumerate(covers[s:s + 8]):
        n = s + k + 1
        im = Image.open(p).resize((480, 275))
        x, y = (k % 4) * 480, (k // 4) * 290
        sheet.paste(im, (x, y + 15))
        d.text((x + 4, y + 2), f"{n:02d} {p.parents[1].name}", fill="black")
        index.append(f"{n:02d} {p.parents[1].parent.name}/{p.parents[1].name}")
    sheet.save(out / f"sheet-{s // 8 + 1}.jpg", quality=85)
(out / "index.txt").write_text("\n".join(index) + "\n")
print(len(covers), "covers", len(range(0, len(covers), 8)), "sheets")
