# 수집과 정리 (Collect and Clean)

> 데이터를 예의 바르게 모은 다음 모델이 보기 전에 이름 붙일 수 있는 규칙으로 고칩니다.

**유형:** 만들기   **선수 지식:** 기본 Python   **시간:** 약 15분

![수집과 정리 (Collect and Clean) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

데이터 정리는 설문 답을 합치기 전에 설문지를 다듬는 일과 같아요. 한 학생은 나이에 "n/a"라고 적었고 다른 학생은 사람이 가질 수 없는 나이를 적었고 설문지 한 장은 두 번 제출됐어요.

시트를 그대로 합치면 두 번 낸 설문지는 두 번 세어지고 말도 안 되는 나이 때문에 평균이 끌려 올라가요. 정리 규칙은 같은 문제를 매번 같은 방식으로 고쳐서 나중에 아무도 짐작할 필요가 없게 해요.

## 핵심 용어

- **robots.txt**: 사이트가 자동 방문자에게 허용하는 경로를 적어 둔 파일입니다. 예의 바른 수집기는 가장 먼저 읽습니다.
- **Duplicate**: 똑같이 반복된 행입니다. 사본을 모두 두면 사실 하나가 두 번 세어집니다.
- **Missing value**: 쓸 수 있는 답이 없는 칸입니다. 비워 두고 0으로 바꾸지 않습니다.
- **Normalise**: 같은 것에 철자 하나만 씁니다. 도시 이름의 빈칸과 대소문자 차이가 하나의 이름이 됩니다.

## 문제

모델은 표에 적힌 것을 실수까지 그대로 배웁니다. 이 표에는 반복된 행과 숫자 자리에 들어간 글자와 410이라는 나이와 두 도시의 철자 네 가지가 있습니다. 무엇을 바꿨는지 숨기지 않고 어떻게 고칠 수 있을까요?

## 개념

수집은 어떤 데이터가 존재하는지를 정하고 정리는 그 데이터를 믿을 수 있는지를 정합니다.

[![지저분한 표가 한 단계씩 고쳐지는 영상](../assets/clip.gif)](../assets/clip.mp4)

*단계마다 표가 바뀌고 아래 숫자가 따라 바뀝니다.*

![페이지를 가져오기 전에 robots.txt에 묻는 흐름](../assets/diagram-polite-fetch.png)

*규칙을 먼저 확인하고 그다음에 가져옵니다.*

![순서대로 이어지는 네 가지 정리 단계](../assets/diagram-cleaning-steps.png)

*각 단계는 모든 행에 적용하는 작은 규칙입니다.*

![단계마다 행 수와 결측 나이와 도시 철자 수의 변화](../assets/fig-counts-by-step.png)

*문제가 글자 뒤에 숨어 있다가 드러나서 결측 나이가 0에서 3으로 늘어납니다.*

<details><summary>The math (optional)</summary>

원래 표는 6행입니다. 반복된 행을 지우면 5행이 남습니다. 나이 `"n/a"`와 `"410"`과 `"-1"`은 모두 결측이 되어서 결측 나이가 0에서 3으로 늘어납니다. 도시 철자 네 가지(`" Seoul"`, `"busan"`, `"SEOUL "`, `"Busan"`)는 Seoul과 Busan 두 이름으로 모입니다.

정리는 idempotent합니다. `clean(clean(x)) == clean(x)`이므로 pipeline을 다시 돌려도 안전합니다.

</details>

## 만들기

가져오기 규칙은 글자이므로 네트워크 없이 시험할 수 있습니다.

```python
def can_fetch(robots_txt, url, agent="learner"):
    rp = robotparser.RobotFileParser()
    rp.parse(robots_txt.splitlines())
    return rp.can_fetch(agent, url)
```

정리는 순서대로 적용하는 작은 함수 네 개입니다. 읽을 수 없는 칸은 `None`이 됩니다.

```python
def to_number(text):
    try:
        return float(text)
    except (TypeError, ValueError):
        return None

def valid_age(x):
    return x if x is not None and 0 <= x <= 120 else None
```

`stages()`는 단계마다 표를 돌려주고 `metrics()`는 행과 결측 칸과 철자 수를 셉니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/04-data-engineering/01-collect-and-clean -q
python3 phases/04-data-engineering/01-collect-and-clean/code/main.py
```

## 실제 도구로 보기

pandas는 각 단계를 한 번에 해 줍니다. `drop_duplicates`와 `to_numeric(errors="coerce")`와 `str.strip().str.title()`입니다. 결측 개수를 `metrics()`와 비교해 보세요.

Sources: [RFC 9309, Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309),
[pandas missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html).

## 결과물

`outputs/skill-clean-a-table.md`는 새 표를 모델에 넣기 전에 돌릴 점검 목록입니다.

## 연습 문제

1. 나이가 `"120"`인 행을 더하고 `valid_age`가 남길지 예측하세요.
2. `valid_age`가 잘못된 나이를 0으로 바꾸게 고치고 평균이 어떻게 되는지 보세요.
3. `/blog/`를 막는 `robots.txt`를 쓰고 블로그 URL 하나로 `can_fetch`를 시험하세요.
