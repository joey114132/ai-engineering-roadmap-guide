# 체인과 그래프 (Chains and Graphs)

> 모델 단계를 고정된 한 줄로 이어 붙이고 자기 답을 스스로 검사하는 되돌아가기를 더해 봅니다.

**유형:** 만들기   **선수 지식:** 11단계 agent loop   **시간:** 약 15분

![체인과 그래프 (Chains and Graphs) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

chain은 급식 줄과 같아요. 쟁반은 언제나 같은 배식대를 같은 순서로 지나가요.

graph는 국을 맛보고 간이 모자라면 냄비로 돌아가는 요리사와 같아요. 줄은 뒤를 돌아보지 않지만 요리사는 맛본 결과를 보고 다음 단계를 골라요. 그래서 모자란 것이 있을 때만 일이 반복돼요.

## 핵심 용어

- **Chain**: 항상 같은 순서로 실행되고 각 단계가 결과를 다음 단계에 넘기는 단계들의 줄입니다.
- **State**: 질문과 지금까지의 답과 아직 빠진 것처럼 한 번의 실행이 함께 보는 공유 메모입니다.
- **Node**: graph의 단계 하나입니다. state를 읽고 갱신한 사본을 돌려줍니다.
- **Edge**: 다음에 어느 node가 실행될지 알려 주는 연결입니다. 고정할 수도 있고 state를 보고 고를 수도 있습니다.
- **Chunk**: 문서를 잘게 나눈 조각 하나입니다. 여기서는 문장 하나이고 검색이 찾을 수 있습니다.

## 문제

답에는 사실 세 가지가 들어가야 하는데 첫 검색은 문장 하나만 찾습니다. chain은 한 번 실행하고 그 빈약한 답을 돌려줍니다. 프로그램은 빈틈을 어떻게 알아채고 나머지를 가져올까요?

## 개념

실제 AI 제품은 자기 작업을 스스로 검사하는 단계가 필요해서 라이브러리는 단계를 chain이나 graph로 그리게 해 줍니다.

[![graph가 draft와 check와 revise를 오가며 세 키워드를 모두 채우는 영상](../assets/clip.gif)](../assets/clip.mp4)

*graph는 여섯 단계를 실행하고 답은 키워드 0개에서 3개로 늘어납니다.*

![chain이 상자 세 개를 한 번씩 실행하는 흐름](../assets/diagram-chain.gif)

*chain에는 되돌아가는 길이 없습니다.*

![graph가 check에서 revise로 갔다가 돌아오는 흐름](../assets/diagram-graph.gif)

*check가 다시 고칠지 끝낼지를 고릅니다.*

![단계마다 채운 키워드 수를 chain과 graph로 비교한 그림](../assets/fig-keys-covered.gif)

*chain은 키워드 1개에서 멈추고 graph는 3개까지 갑니다.*

<details><summary>The math (optional)</summary>

chain은 함수 합성입니다. `(f | g)(x) = g(f(x))`입니다. graph는 반복문입니다. node를 실행하고 새 state를 저장한 다음 edge가 END를 가리킬 때까지 edge를 따라 다음 node로 갑니다.

여기서 첫 검색은 키워드 3개 중 1개를 채웁니다. revise가 한 번에 문장 하나를 더하므로 두 번 필요합니다. 경로는 draft, check, revise, check, revise, check라서 모두 6단계입니다. `max_steps` 상한은 끝나지 않는 반복을 멈춥니다.

</details>

## 만들기

단계는 `|`로 다음 단계에 이어지고 검색은 질문과 겹치는 낱말이 가장 많은 문장을 고릅니다.

```python
class Step:
    def __init__(self, fn): self.fn = fn
    def __call__(self, x): return self.fn(x)
    def __or__(self, other): return Step(lambda x: other(self(x)))

def retrieve(sents, question):
    return max(sents, key=lambda s: len(words(s) & words(question)))
```

graph 실행기는 node를 부르고 state를 저장한 뒤 edge에게 다음 행선지를 묻습니다.

```python
while node != "END":
    state = nodes[node](state)
    trace.append((node, state))
    node = edges[node](state) if callable(edges[node]) else edges[node]
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/12-ai-frameworks-and-libraries/01-chains-and-graphs -q
python3 phases/12-ai-frameworks-and-libraries/01-chains-and-graphs/code/main.py
```

## 실제 도구로 보기

LangChain은 chain의 부품과 모델 공통 인터페이스를 줍니다.
LangGraph는 상태를 가진 agent를 위한 low-level framework로 `run_graph`처럼 node와 edge와 공유 state를 씁니다. LlamaIndex는 chunk 인덱스를 대신 만들어 줍니다.
각각을 이 레슨의 버전과 비교해 보세요.

Sources: [LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview),
[LangChain introduction](https://python.langchain.com/docs/introduction/),
[LlamaIndex documentation](https://docs.llamaindex.ai/en/stable/).

## 결과물

`outputs/skill-chain-or-graph.md`는 작업에 graph가 필요한지 판단하고 모든 반복에 상한이 있는지 확인합니다.

## 연습 문제

1. `KEYS`에 네 번째 키워드와 그 문장을 더하고 단계 수를 예측하세요.
2. 레슨 실행에서 `max_steps=4`로 두고 무슨 일이 생기는지 말하세요.
3. `check`가 세 키워드 중 둘만 채워도 통과하게 바꾸고 경로를 비교하세요.
