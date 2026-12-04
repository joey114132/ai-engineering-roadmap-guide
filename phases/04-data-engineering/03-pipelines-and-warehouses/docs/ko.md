# 파이프라인과 웨어하우스 (Pipelines and Warehouses)

> 원본 파일을 질문할 수 있는 표로 옮기되 안전하게 다시 돌릴 수 있는 단계로 만듭니다.

**유형:** 만들기   **선수 지식:** 수집과 정리, 기본 SQL   **시간:** 약 15분

![파이프라인과 웨어하우스 (Pipelines and Warehouses) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

가게의 영수증은 매일 들어오고 매일 같은 단계를 거쳐 매출 요약이 돼요. pipeline은 그 일과를 적어 두어 매번 똑같이 돌게 한 것이에요.

손대지 않은 영수증을 먼저 보관하세요. 요약 규칙에 실수가 있으면 가게에 다시 가지 않고 규칙만 고친 다음 영수증으로 다시 만들면 돼요. 그다음 warehouse는 요약을 표로 저장해요.

## 핵심 용어

- **ETL**: extract, transform, load입니다. 코드에서 먼저 모양을 바꾸고 결과만 저장합니다.
- **ELT**: extract, load, transform입니다. 원본을 먼저 저장하고 데이터베이스 안에서 SQL로 모양을 바꿉니다.
- **Idempotent**: 두 번 돌려도 한 번 돌린 것과 결과가 같습니다.
- **Fact table**: 하루 지출처럼 측정된 사건이나 합계를 담은 표입니다.
- **Dimension table**: 사용자처럼 fact가 가리키는 이름을 담은 작은 표입니다.

## 문제

원본 구매 행 여섯 개가 들어오는데 금액 하나가 "x"입니다. 사용자별 일일 합계를 만들고 "사용자마다 얼마를 썼나?"를 질의 한 번으로 답하고 싶습니다. 내일 같은 작업을 다시 돌려도 아무것도 두 배가 되지 않아야 합니다.

## 개념

pipeline은 extract와 load와 transform을 다시 돌려도 해가 없게 쓴 것입니다.

[![원본 행이 SQL을 지나 일별 합계가 되는 영상](../assets/clip.gif)](../assets/clip.mp4)

*원본 행 여섯 개의 복사본이 SQL 관문을 지납니다. 잘못된 행은 걸러지고 합계 네 개가 쌓입니다.*

![ETL은 적재 전에 ELT는 적재 후에 모양을 바꾼다](../assets/diagram-etl-vs-elt.png)

*ELT는 원본 사본을 남기므로 고친 규칙을 다시 돌릴 수 있습니다.*

![원본 표에서 fact 표로 가고 사용자 dimension과 만나는 흐름](../assets/diagram-warehouse-star.png)

*fact에는 숫자가 있고 dimension에는 이름이 있습니다.*

![단계마다 남는 행 수와 사용자별 총지출](../assets/fig-rows-and-spend.png)

*원본 행 여섯 개가 일별 행 네 개와 사용자 셋이 됩니다.*

<details><summary>The math (optional)</summary>

원본 여섯 행 가운데 금액이 잘못된 행이 하나라서 5행이 받아들여집니다. 이 행들은 (user, day) 묶음 4개로 나뉩니다. ana의 첫째 날은 10.5 + 4.5 = 15이고 ana의 둘째 날은 4.5이고 bo의 둘째 날은 3이고 cy의 둘째 날은 7입니다.

사용자별로 더하면 ana는 19.5이고 bo는 3이고 cy는 7입니다. SQL 작업과 Python 작업 모두 같은 4행을 만듭니다.

</details>

## 만들기

파일을 batch 이름표와 함께 손대지 않고 적재합니다. batch를 다시 적재하면 교체되므로 다시 돌려도 행이 중복되지 않습니다.

```python
def load_raw(con, text, batch):
    con.execute("DELETE FROM raw_events WHERE batch = ?", (batch,))
    con.executemany("INSERT INTO raw_events VALUES (?, ?, ?, ?)", rows)
```

변환은 원본에서 합계를 다시 만드는 SQL 문 하나라서 언제든 다시 돌릴 수 있습니다.

```python
con.execute("DELETE FROM daily_spend")
con.execute("INSERT INTO daily_spend SELECT user, ts, SUM(CAST(amount AS REAL)) "
            "FROM raw_events WHERE CAST(amount AS REAL) > 0 GROUP BY user, ts")
```

`etl_python()`은 같은 일을 Python으로 하고 `build_warehouse()`는 `dim_user`와 `fact_spend`를 더합니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/04-data-engineering/03-pipelines-and-warehouses -q
python3 phases/04-data-engineering/03-pipelines-and-warehouses/code/main.py
```

## 실제 도구로 보기

실제 pipeline에는 scheduler와 진짜 warehouse가 더해지지만 모양은 같습니다. 원본을 두고 변환하고 내어 줍니다. 같은 파일에서 `etl_python()`을 SQL 결과와 비교해 보세요.

Sources: [SQLite documentation](https://www.sqlite.org/docs.html),
[Python sqlite3](https://docs.python.org/3/library/sqlite3.html).

## 결과물

`outputs/skill-rerunnable-pipeline.md`는 pipeline이 원본을 남기고 다시 돌려도 견디는지 점검합니다.

## 연습 문제

1. b2라는 batch를 행 하나와 함께 적재하고 새 합계를 예측하세요.
2. 10보다 큰 금액을 거르도록 규칙을 바꾸고 `transform()`만 다시 돌리세요.
3. `dim_day` 표를 더하고 fact 표가 무엇을 가리킬지 설명하세요.
