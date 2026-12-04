# 표와 그림 (Tables and Plots)

> 표를 열로 읽어 묶고 평균이 감추는 것을 그림이 왜 보여 주는지 확인합니다.

**유형:** 만들기   **선수 지식:** 한꺼번에 계산하는 배열   **시간:** 약 15분

![표와 그림 (Tables and Plots) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

평균은 무리를 한 줄로 요약한 것이에요. 두 반이 같은 평균 점수를 받아도 한 반은 비슷한 학생들로 가득하고 다른 반은 우등생과 부진한 학생으로 갈라져 있을 수 있어요.

그림은 학생 모두를 한 장에 올려서 갈라진 모습을 바로 보여 줘요. 표는 사실을 담고 요약은 그것을 줄이며 그림은 줄이면서 중요한 것이 빠지지 않았는지 확인해요.

## 핵심 용어

- **Table**: 기록을 한 줄씩 늘어놓고 이름 붙은 항목마다 값을 하나씩 담은 것입니다.
- **Column**: 정확도처럼 이름 하나가 붙은 항목의 모든 값입니다.
- **Group by**: 모델 이름 같은 key로 행을 나누어 그룹마다 따로 다룹니다.
- **Distribution**: 한 열의 값이 어떻게 퍼져 있는지입니다.
- **Histogram**: 폭이 같은 구간마다 값이 몇 개인지 세어 막대로 그린 것입니다.

## 문제

모델 두 개를 각각 여러 번 돌렸고 둘 다 평균 정확도가 80퍼센트입니다. 표에는 실행마다 한 행이 있고 점수 하나는 비어 있습니다. 두 모델은 똑같이 좋을까요?

## 개념

실험과 데이터는 표로 오므로 표를 바르게 읽고 묶고 그리는 것이 데이터 분석의 대부분입니다.

[![같은 평균 막대 두 개에 실행이 점으로 떨어지는 영상](../assets/clip.gif)](../assets/clip.mp4)

*막대는 같습니다. 점을 찍으면 모델 B가 낮은 실행과 높은 실행으로 갈립니다.*

![표에서 그림까지의 흐름](../assets/diagram-table-to-picture.png)

*숫자 하나가 필요하면 요약하고 값을 보려면 그림을 그립니다.*

![질문에 맞는 그림 고르기](../assets/diagram-pick-a-plot.png)

*습관이 아니라 질문으로 그림을 고릅니다.*

![평균 막대와 모든 실행의 비교](../assets/fig-mean-vs-runs.png)

*왼쪽은 같은 평균이고 오른쪽은 모든 실행이며 B가 두 무리로 갈립니다.*

<details><summary>The math (optional)</summary>

모델 A의 점수 여덟 개를 더하면 6.40이라서 평균은 6.40 / 8 = 0.80입니다. 모델 B의 유효한 점수 여덟 개도 합이 6.40이라 0.80입니다. 빈 실행은 0으로 세지 않고 건너뛰기 때문입니다.

이웃한 정렬 점수 사이의 가장 넓은 간격은 A가 0.02이고 B가 0.34입니다. A의 퍼짐은 0.02보다 작고 B의 퍼짐은 0.15보다 큽니다.

</details>

## 만들기

`read_table`은 CSV 글을 열마다 배열 하나로 바꾸고 빈 칸은 NaN으로 만듭니다. `group`은 모델마다 점수를 모으며 NaN은 뺍니다.

```python
vals = t[col]
return {str(k): vals[(t[by] == k) & ~np.isnan(vals)] for k in sorted(set(t[by]))}
```

`summary`는 평균과 퍼짐을 주고 `biggest_gap`은 가장 넓은 빈틈을 찾으며 `counts`는 히스토그램 막대를 줍니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/03-python-for-ai/02-tables-and-plots -q
python3 phases/03-python-for-ai/02-tables-and-plots/code/main.py
```

## 실제 도구로 보기

pandas는 같은 표를 `pd.read_csv`로 읽고 `groupby`로 묶으며 matplotlib이 그림을 그립니다. 둘은 코드로만 보여 주므로 테스트에는 필요하지 않습니다.

Sources: [pandas groupby](https://pandas.pydata.org/docs/user_guide/groupby.html),
[matplotlib scatter](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.scatter.html).

## 결과물

`outputs/skill-plot-before-you-trust.md`는 결론을 쓰기 전에 요약표를 그림과 대조해 확인합니다.

## 연습 문제

1. B의 빈 점수를 0.50으로 바꾸고 B의 새 평균을 예측한 다음 실행해 보세요.
2. `where`로 0.9를 넘는 실행만 남기고 모델마다 몇 개인지 세어 보세요.
3. `counts`를 구간 8개 대신 4개로 써 보고 무엇이 아직 보이는지 말하세요.
