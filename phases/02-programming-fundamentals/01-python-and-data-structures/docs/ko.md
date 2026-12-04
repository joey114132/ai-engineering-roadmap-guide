# 파이썬과 자료구조 (Python and Data Structures)

> dict와 heap과 작은 class로 자료 더미에서 중요한 것을 세어 보고 구조가 속도를 정하는 이유를 봅니다.

**유형:** 만들기   **선수 지식:** 없음   **시간:** 약 15분

![파이썬과 자료구조 (Python and Data Structures) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

dict는 표를 주면 코트를 내주는 보관소 창구처럼 key로 항목을 한 번에 찾아요. list는 옷걸이 줄 자체여서 이름표가 맞을 때까지 걸린 옷을 하나씩 지나가야 해요.

그래서 dict로 낱말을 세면 글이 길어져도 낱말이 바로 자기 칸으로 가므로 빠르게 유지돼요. 그다음 heap이 가장 많은 몇 개만 곁에 두어서 그중 가장 약한 것이 항상 다음에 나가요.

## 핵심 용어

- **List**: 항목을 순서대로 담은 것입니다. 하나를 찾으려면 하나씩 확인해야 합니다.
- **Dict**: key에서 value로 가는 표입니다. 아무리 커져도 key 하나를 찾는 데 한 걸음쯤 걸립니다.
- **Heap**: 가장 작은 항목이 항상 맨 앞에 오도록 늘어놓은 list입니다. 넣고 빼는 일이 빠릅니다.
- **Dataclass**: 이름 붙은 필드 묶음을 위한 Python class로 반복되는 코드를 대신 써 줍니다.
- **Big-O**: 자료가 늘 때 걸음 수가 얼마나 늘어나는지입니다. 상수라면 늘지 않습니다.

## 문제

모델의 학습 글에는 낱말이 수백만 개 있고 가장 흔한 몇 개를 알고 싶습니다. 모든 횟수를 정렬하면 되지만 남기지도 않을 낱말에 힘을 낭비합니다. 대신 무엇이 필요할까요?

## 개념

AI 자료 작업은 모두 세거나 순위를 매기거나 찾는 일이고 알맞은 구조가 자료가 늘어도 빠르게 지켜 줍니다.

[![낱말이 도착할 때마다 막대가 자라고 순위가 바뀌는 영상](../assets/clip.gif)](../assets/clip.mp4)

*낱말이 올 때마다 막대가 자라고 다른 낱말을 앞지르면 그 자리를 차지합니다.*

![낱말이 dict와 heap을 거쳐 상위 3개가 되는 흐름](../assets/diagram-words-to-top-k.png)

*dict가 세고 크기 3의 heap이 이긴 낱말을 남깁니다.*

![list 탐색과 dict 조회 비교](../assets/diagram-list-vs-dict.png)

*list는 모든 항목을 확인할 수 있고 dict는 자기 칸으로 바로 갑니다.*

![자료가 늘 때 하나를 찾는 걸음 수](../assets/fig-list-vs-dict.png)

*list 탐색은 자료와 함께 늘고 dict는 1걸음에 머뭅니다.*

<details><summary>The math (optional)</summary>

글에는 낱말이 24개 있고 서로 다른 낱말은 11개입니다. 상위 3개는 the 8, model 3, text 3입니다. 동점이면 알파벳에서 앞선 낱말이 먼저라서 model이 text보다 앞에 옵니다.

항목이 1000개인 list는 비교가 최대 1000번 필요하고 dict는 평균 1번의 조회면 됩니다. list에 담은 heap에서 `i`번 칸의 부모는 `(i - 1) // 2`번 칸이고 항목은 나무의 높이만큼만 위아래로 움직입니다. k개만 남기면 서로 다른 낱말 n개에 대해 비용은 대략 `n log k`입니다.

</details>

## 만들기

`count_words`는 dict를 씁니다. `Entry`는 순서로 어느 항목이 더 약한지 알려 주는 frozen dataclass입니다. heap은 새로 넣은 항목이 부모보다 작으면 위로 올립니다.

```python
def push(self, x):
    a = self.a
    a.append(x)
    i = len(a) - 1
    while i and a[i] < a[(i - 1) // 2]:
        a[i], a[(i - 1) // 2] = a[(i - 1) // 2], a[i]
        i = (i - 1) // 2
```

`top_k`는 낱말마다 항목을 넣고 heap에 k개보다 많아지면 가장 약한 것을 꺼냅니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/02-programming-fundamentals/01-python-and-data-structures -q
python3 phases/02-programming-fundamentals/01-python-and-data-structures/code/main.py
```

## 실제 도구로 보기

표준 라이브러리에는 `collections.Counter`와 `heapq`가 있습니다. `Heap`을 `heapq.heappush`와 `top_k`를 `Counter.most_common`과 비교해 보세요.

Sources: [The Python Tutorial](https://docs.python.org/3/tutorial/),
[heapq](https://docs.python.org/3/library/heapq.html).

## 결과물

`outputs/skill-pick-a-structure.md`는 세기와 찾기와 순위 매기기 작업에 list와 dict와 set과 heap 중 무엇을 쓸지 고릅니다.

## 연습 문제

1. k를 1로 하여 `top_k`를 한 번 더 호출하고 어느 낱말이 나오는지 말하세요.
2. `Entry`가 동점일 때 알파벳이 뒤인 낱말을 앞세우도록 바꾸고 model과 text 중 무엇이 이기는지 보세요.
3. 낱말 100,000개로 `scan_steps`와 `word in counts`의 시간을 재고 차이를 설명하세요.
