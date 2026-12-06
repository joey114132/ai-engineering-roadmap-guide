# 기억과 계획 (Memory and Planning)

> agent에게 맞는 사실을 꺼내 오는 기억과 단계를 순서대로 실행하고 실패해도 버티는 계획을 줘 봅니다.

**유형:** 만들기   **선수 지식:** 에이전트 루프   **시간:** 약 15분

![기억과 계획 (Memory and Planning) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

메시지 하나가 끝날 때마다 전부 잊는 agent는 수첩이 없는 요리사와 같아요. 수첩이 있으면 어제 배운 것을 찾아보고 레시피가 있으면 어느 단계가 먼저인지 알아요.

기억은 "내가 이미 아는 게 뭐지?"에 답하고 계획은 "다음에 뭘 하지, 한 단계가 실패하면 어떡하지?"에 답해요.

## 핵심 용어

- **Short-term memory**: 모델의 창 안에 들어가는 최근 메시지입니다. 오래된 것은 밀려납니다.
- **Long-term memory**: 대화 밖에 저장한 사실입니다. 질문에 필요할 때 agent가 찾아봅니다.
- **Recall**: 지금 질문에 중요한 저장된 사실을 찾아내는 일입니다.
- **Plan**: 단계의 목록입니다. 어떤 단계는 다른 단계가 먼저 끝나야 합니다.
- **Retry**: 실패한 단계를 포기하기 전에 다시 실행하는 것입니다.

## 문제

사용자가 한 번 Python을 선호한다고 말했고 일주일 뒤에 스크립트에 어떤 언어를 쓸지 묻습니다. agent는 옛 메시지를 모두 들고 다닐 수 없으므로 그 사실 하나를 찾아야 합니다. 데이터 작업에는 서로 의존하는 단계도 있고 한 단계가 가끔 실패합니다.

## 개념

recall은 저장된 사실마다 점수를 매기고 계획은 필요한 단계가 끝난 뒤에야 각 단계를 실행합니다.

[![계획의 단계가 켜지고 실패한 단계가 다시 도는 영상](../assets/clip.gif)](../assets/clip.mp4)

*train 단계가 한 번 실패하고 다시 시도해서 통과합니다. 아래에서는 기억 점수가 채워집니다.*

![기억을 꺼내는 과정](../assets/diagram-recall.gif)

*겹치는 낱말이 있어야 사실에 점수가 생깁니다.*

![의존 순서대로 실행되는 계획](../assets/diagram-plan.gif)

*report는 train과 stats를 둘 다 기다립니다.*

![사실 점수와 계획 실행](../assets/fig-recall-and-plan.gif)

*계속 실패하는 단계는 report를 막지만 stats는 막지 않습니다.*

<details><summary>The math (optional)</summary>

사실의 점수는 관련도에 최신도 보너스를 더한 값입니다. 관련도는 질문의 낱말 가운데 그 사실이 담은 낱말의 비율입니다. 보너스는 0.3 × 0.5^(나이 / 4)이므로 시간 단위 네 개마다 절반이 됩니다.

시간 4에 스크립트를 묻는 질문에서 Python 사실은 낱말 4개 중 3개가 겹쳐서 0.75 + 0.3 × 0.5 = 0.9점입니다. 짧은 답변 사실은 4개 중 1개가 겹치고 더 최근이라 0.25 + 0.252 = 0.502점입니다. 땅콩 사실은 0.428점입니다.

창은 낱말 수의 합이 예산에 들어가는 가장 최근 메시지를 남깁니다.

</details>

## 만들기

`Memory.scores`는 질문과 겹치는 정도에 먼저 점수를 주고 최신도에 나중에 줍니다. 겹치는 낱말이 없는 사실은 점수가 없어서 방금 들어온 무관한 사실도 꺼내지 않습니다.

```python
rel = len(q & words(it["text"])) / len(q)
score = rel + 0.3 * 0.5 ** ((now - it["t"]) / half_life)
```

`run_plan`은 `TopologicalSorter` 순서로 단계를 걷습니다. 실패한 단계는 다시 시도하고 필요한 단계가 끝내 성공하지 못한 단계는 건너뜁니다.

```python
for attempt in range(1, retries + 2):
    try:
        acts[step]()
    except RuntimeError:
        trace.append((step, attempt, "fail"))
    else:
        trace.append((step, attempt, "ok"))
        ok.add(step)
        break
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/11-ai-agents/02-memory-and-planning -q
python3 phases/11-ai-agents/02-memory-and-planning/code/main.py
```

## 실제 도구로 보기

실제 agent는 사실을 embedding으로 벡터 데이터베이스에 저장하고 RAG 단계에서처럼 뜻으로 꺼냅니다. LangGraph는 agent를 우리 계획처럼 단계의 그래프로 나타냅니다.

Sources: [LangGraph documentation](https://langchain-ai.github.io/langgraph/),
[Python graphlib](https://docs.python.org/3/library/graphlib.html).

## 결과물

`outputs/skill-agent-memory-plan-check.md`는 agent의 기억과 계획에 recall 한계, 재시도, 막힌 단계가 있는지 살펴봅니다.

## 연습 문제

1. `half_life`를 키우고 꺼낸 사실의 순서가 어떻게 바뀌는지 말하세요.
2. `report`가 필요한 단계 `deploy`를 더하고 `train`이 계속 실패할 때의 기록을 예측하세요.
3. 예산 2로 `window`를 부르고 결과를 설명하세요.
