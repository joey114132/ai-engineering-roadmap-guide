# 프롬프트와 컨텍스트 창 (Prompts and Context Windows)

> 프롬프트를 실험처럼 시험하고 컨텍스트 창이 가득 차면 무엇이 버려지는지 봅니다.

**유형:** 만들기   **선수 지식:** 파이썬 기초   **시간:** 약 15분

![프롬프트와 컨텍스트 창 (Prompts and Context Windows) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

모델은 건네받은 종이에 적힌 것만으로 일해요. 같은 부탁도 말을 달리하면 결과가 달라질 수 있어서 몇 가지 사례에 시험해 보고 점수가 가장 높은 것을 골라요.

종이에는 크기 제한이 있어서 놓을 수 있는 장수가 정해진 책상과 같아요. 책상이 가득 찬 채 새 종이가 오면 가장 오래된 종이가 버려져요. 그 종이에만 적혀 있던 내용은 사라져요.

## 핵심 용어

- **Prompt**: 모델에 주는 글입니다. 지시와 예시와 질문이 들어 있습니다.
- **Evaluation**: 정답을 아는 사례에 prompt를 돌려 몇 개나 맞히는지 세는 일입니다.
- **Context window**: 모델이 한 번의 요청에서 읽고 쓸 수 있는 글의 최대 양입니다. prompt와 답을 합친 것입니다.
- **Trimming**: system message는 남기고 가장 오래된 메시지부터 버려서 대화를 창에 맞추는 일입니다.

## 문제

프롬프트의 말을 바꿨더니 답이 좋아 보이지만 질문은 하나만 해 봤습니다. 긴 대화에서는 어시스턴트가 갑자기 주문번호를 잊어버립니다. 무엇이 프롬프트 변경을 진짜로 만들며 그 번호는 어디로 갔을까요?

## 개념

프롬프트 변경은 시험이 그렇다고 말할 때만 인정되고 창 밖의 글은 모델에게 보이지 않습니다.

[![대화 메시지가 도착하며 가장 오래된 것이 창에서 버려지는 영상](../assets/clip.gif)](../assets/clip.mp4)

*메시지가 도착하고 가장 오래된 것은 회색이 되며 고정하기 전까지 주문번호는 사라집니다.*

![프롬프트 시험: 답하기, 맞은 수 세기, 최고 고르기](../assets/diagram-prompt-test-loop.png)

*한 가지만 바꾸고 같은 사례로 돌려서 점수가 가장 높은 것을 고릅니다.*

![system, 오래된 메시지, 새 메시지가 창을 두고 겨루는 모습](../assets/diagram-window.png)

*system message는 남고 가장 오래된 메시지부터 나갑니다.*

![예산별 prompt 점수와 남는 메시지 수](../assets/fig-prompt-scores-and-budget.png)

*통과하는 표현은 하나뿐이고 오래된 사실은 가장 큰 예산에서야 돌아옵니다.*

<details><summary>The math (optional)</summary>

prompt의 점수는 맞은 수를 사례 수로 나눈 것입니다. bare와 polite는 3개 중 0개 strict는 3개 중 3개입니다. 대화는 system message 3단어 주문 메시지 6단어 7단어짜리 잡담 10개 질문 6단어입니다. 모두 합치면 85단어입니다.

예산이 40이면 창에는 system message(3) 잡담 4개(28) 질문(6)으로 37단어가 남습니다. 주문 메시지는 버려집니다. 예산이 85가 되어야 들어갑니다.

</details>

## 만들기

`score`는 모든 사례를 돌립니다. `fit`은 system message를 남기고 예산이 허락하는 동안 가장 새 메시지부터 거슬러 올라갑니다.

```python
def score(template):
    return sum(call_model(template.format(text=t)).strip() == want for t, want in CASES)

def fit(messages, budget):
    system, rest = messages[0], messages[1:]
    used, kept = count(system["content"]), []
    for msg in reversed(rest):
        n = count(msg["content"])
        if used + n > budget:
            break
        kept.append(msg)
        used += n
    return [system] + kept[::-1], used
```

`pin`은 사실을 system message에 복사하고 `fit`은 그것을 버리지 않습니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/08-large-language-models/02-prompts-and-context-windows -q
python3 phases/08-large-language-models/02-prompts-and-context-windows/code/main.py
```

## 실제 도구로 보기

`call_model`을 실제 API 호출로 바꾸고 `count`를 제공 업체의 token 계산기로 바꿔 보세요. prompt별 점수를 비교한 다음 어떤 사실이 trimming에서 살아남는지 확인합니다.

Sources: [Anthropic prompt engineering](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview),
[context windows](https://docs.anthropic.com/en/docs/build-with-claude/context-windows),
[Lost in the Middle](https://arxiv.org/abs/2307.03172).

## 결과물

`outputs/skill-prompt-and-window-check.md`는 사례로 prompt를 시험하고 창이 무엇을 버리는지 확인해 줍니다.

## 연습 문제

1. 네 번째 prompt와 네 번째 사례를 더하고 `best_prompt`를 다시 돌리세요.
2. 질문과 주문 메시지가 함께 들어가는 가장 작은 예산을 찾으세요.
3. `fit`이 첫 번째 사용자 메시지도 남기게 바꾸고 무엇을 치러야 하는지 말하세요.
