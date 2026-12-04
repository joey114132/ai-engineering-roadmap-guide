# 레슨 04/01: 표준 라이브러리로 만든 수집 규칙(robots.txt, HTML 파싱)과 단계별 데이터 정리
from html.parser import HTMLParser
from urllib import robotparser

RAW = [  # a messy table: a repeated row, text for numbers, impossible ages, three spellings of one city
    {"id": 1, "age": "34", "city": " Seoul"},
    {"id": 2, "age": "n/a", "city": "busan"},
    {"id": 2, "age": "n/a", "city": "busan"},
    {"id": 3, "age": "29", "city": "SEOUL "},
    {"id": 4, "age": "410", "city": None},
    {"id": 5, "age": "-1", "city": "Busan"},
]

def can_fetch(robots_txt: str, url: str, agent: str = "learner") -> bool:
    rp = robotparser.RobotFileParser()
    rp.parse(robots_txt.splitlines())
    return rp.can_fetch(agent, url)

class _Titles(HTMLParser):
    def __init__(self):
        super().__init__()
        self.found, self.h2, self.a = [], False, False

    def handle_starttag(self, tag, attrs):
        self.h2 |= tag == "h2"
        self.a = self.h2 and tag == "a"

    def handle_endtag(self, tag):
        self.h2 &= tag != "h2"
        self.a &= tag != "a"

    def handle_data(self, data):
        if self.a:
            self.found.append(data.strip())

def titles(html: str) -> list[str]:
    p = _Titles()
    p.feed(html)
    return p.found

def drop_duplicates(rows: list[dict]) -> list[dict]:
    return [r for i, r in enumerate(rows) if r not in rows[:i]]  # the first copy stays

def to_number(text) -> float | None:
    try:
        return float(text)
    except (TypeError, ValueError):
        return None  # missing stays missing, it never turns into 0

def valid_age(x: float | None) -> float | None:
    return x if x is not None and 0 <= x <= 120 else None

def tidy_city(c: str | None) -> str | None:
    return None if c is None else c.strip().title()

def stages(rows: list[dict]) -> list[list[dict]]:
    out = [[dict(r) for r in rows]]
    out.append(drop_duplicates(out[-1]))
    out.append([{**r, "age": to_number(r["age"])} for r in out[-1]])
    out.append([{**r, "age": valid_age(r["age"])} for r in out[-1]])
    out.append([{**r, "city": tidy_city(r["city"])} for r in out[-1]])
    return out

def clean(rows: list[dict]) -> list[dict]:
    return stages(rows)[-1]  # all four steps, safe to run twice

def metrics(rows: list[dict]) -> dict:
    return {
        "rows": len(rows),
        "missing_ages": sum(r["age"] is None for r in rows),
        "missing_cities": sum(r["city"] is None for r in rows),
        "spellings": len({r["city"] for r in rows if r["city"] is not None}),
    }

if __name__ == "__main__":
    for i, s in enumerate(stages(RAW)):
        print(i, metrics(s))
