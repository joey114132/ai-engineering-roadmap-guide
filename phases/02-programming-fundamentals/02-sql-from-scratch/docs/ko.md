# 처음부터 만드는 SQL (SQL From Scratch)

> SELECT로 표에 질문하고 WHERE와 JOIN과 GROUP BY를 직접 만들어 무슨 일을 하는지 봅니다.

**유형:** 만들기   **선수 지식:** 없음   **시간:** 약 15분

![처음부터 만드는 SQL (SQL From Scratch) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

SQL 질의는 행으로 이루어진 표에 질문을 하는 것이에요. join은 학생 번호가 적힌 출석부에 각 번호의 이름을 적은 다른 종이를 이어 붙이는 것처럼 두 표를 같은 id로 연결해요.

점수 옆에 이름을 적으려면 번호마다 두 번째 종이에서 찾아봐요. 그다음 group by는 같은 이름의 행을 한 더미로 모으고 더미마다 세거나 평균을 내서 이름마다 답 하나를 얻어요.

## 핵심 용어

- **Table**: 데이터를 행과 열로 늘어놓은 것으로 행 하나가 기록 하나입니다.
- **Join**: 두 표에서 key 열의 값이 같은 행끼리 이어 붙입니다.
- **Group by**: 값이 같은 행을 한 더미로 모아 더미마다 결과 하나를 만듭니다.
- **NULL**: 비어 있는 값입니다. 0이 아니며 이 값과의 비교는 참이 되지 않습니다.
- **Index**: 행을 하나씩 확인하지 않고 key로 찾게 해 주는 찾기표입니다.

## 문제

학습 데이터가 표 두 개에 나뉘어 있습니다. 길이가 적힌 리뷰 표와 레이블 이름 표입니다. 긍정 리뷰와 부정 리뷰 중 어느 쪽이 더 길까요? 표 하나에는 답이 없습니다.

## 개념

AI 데이터는 대부분 표에 있고 거르기와 잇기와 묶기와 세기 네 가지로 대부분의 질문에 답할 수 있습니다.

[![리뷰가 레이블 더미로 날아가며 개수가 늘어나는 영상](../assets/clip.gif)](../assets/clip.mp4)

*리뷰마다 자기 레이블을 찾아 더미에 떨어집니다. 레이블이 없는 리뷰 하나는 빠집니다.*

![SELECT 하나의 네 단계](../assets/diagram-select-steps.png)

*FROM, JOIN, GROUP BY를 거쳐 COUNT와 AVG가 나옵니다.*

![join이 각 행을 index에서 찾는 방법](../assets/diagram-join-lookup.png)

*찾은 행은 이어 붙이고 짝이 없는 행은 빼거나 빈 채로 남깁니다.*

![레이블마다 리뷰 수와 평균 낱말 수](../assets/fig-group-by-label.png)

*긍정 리뷰가 가장 많고 부정 리뷰가 가장 깁니다.*

<details><summary>The math (optional)</summary>

리뷰는 13개이고 그중 12개가 레이블과 짝이 맞습니다. 마지막 리뷰가 없는 레이블 9를 가리키기 때문입니다. 긍정은 행이 5개이지만 길이 하나가 비어 있어서 `COUNT(*)`는 5이고 `COUNT(words)`는 4입니다. 평균은 (12 + 8 + 15 + 9) / 4 = 11.0입니다.

부정의 평균은 (31 + 40 + 35 + 28) / 4 = 33.5이고 중립은 (25 + 22 + 18) / 3 = 21.7입니다. 모든 행 쌍을 확인하면 13 × 3 = 39번 비교하지만 index 하나를 만들고 13번 찾으면 3 + 13 = 16번입니다.

</details>

## 만들기

`join`은 오른쪽 표의 index를 한 번 만들고 왼쪽 행마다 그것으로 찾습니다.

```python
index = {}
for r in right:
    index.setdefault(r[key], []).append(r)
for row in left:
    out += [{**row, **r} for r in index.get(row[key], [])]
```

`group_stats`는 key마다 한 더미를 만들고 비어 있지 않은 값만 평균을 냅니다. `main.py`는 같은 행을 `sqlite3`에도 넣어서 테스트가 둘을 비교합니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/02-programming-fundamentals/02-sql-from-scratch -q
python3 phases/02-programming-fundamentals/02-sql-from-scratch/code/main.py
```

## 실제 도구로 보기

Python은 SQLite를 `sqlite3`로 함께 제공하므로 서버 없이 같은 질의가 돌아갑니다. `SQL`을 `group_stats`와 비교해 보세요.

Sources: [SQLite SELECT syntax](https://www.sqlite.org/lang_select.html),
[the sqlite3 module](https://docs.python.org/3/library/sqlite3.html).

## 결과물

`outputs/skill-sql-sanity-check.md`는 join과 group by에서 사라진 행과 이중 계산과 NULL 함정을 점검합니다.

## 연습 문제

1. 20낱말 이하인 리뷰에 `where`를 돌려 개수를 예측하세요.
2. `keep_left=True`를 쓰고 어느 행의 이름이 비는지 말하세요.
3. `labels`에서 시작하는 LEFT JOIN으로 리뷰가 없는 레이블을 찾는 SQL을 쓰세요.
