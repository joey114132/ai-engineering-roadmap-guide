# 챗봇 (A Chatbot)

> 기록을 직접 들고 단어를 스트리밍하고 턴마다 로그를 남기며 자르면 잊게 될 사실을 기억시키는 챗봇을 만듭니다.

**유형:** 만들기   **선수 지식:** 17/01 프롬프트 주입과 guardrail   **시간:** 약 15분

![챗봇 (A Chatbot) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

챗봇에는 기억이 없어요. 앱은 질문할 때마다 지금까지의 대화를 한 묶음으로 모델에게 건네요. 질문마다 낯선 사람에게 일기의 마지막 쪽들을 쥐여 주는 것과 같아요. 들어가지 않는 쪽은 빠지므로 오래된 쪽에 적힌 사실은 사라져요. 그 사실을 늘 같이 건네는 메모지에 적어 두면 남아요.

## 핵심 용어

- **Message history**: 앱이 새 질문마다 모델에게 보내는 이전 메시지 목록입니다.
- **System prompt**: 이전 메시지와 따로 매 호출에 함께 보내는 고정 지시입니다.
- **Context window**: 모델이 한 번의 호출에서 읽을 수 있는 최대 글의 양입니다. 넘으면 오래된 메시지를 버려야 합니다.
- **Streaming**: 답이 만들어지는 대로 단어씩 화면에 보내는 일입니다.
- **Pinned fact**: 앱이 직접 저장해 두었다가 매 호출마다 system prompt에 붙이는 사실입니다.

## 문제

사용자가 첫 메시지에서 이름을 말해요. 여섯 턴 뒤에 이름이 뭐냐고 물어요. 기록 한도 때문에 그 메시지는 이미 버려졌어요. 봇은 뭐라고 답하고 어떻게 고쳐야 할까요?

## 개념

모델은 호출 사이에 아무것도 기억하지 않으므로 기록과 한도와 로그는 내 코드가 맡아야 합니다.

[![메시지 막대가 쌓이고 모델이 보는 창이 이름을 지나 미끄러지는 영상](../assets/clip.gif)](../assets/clip.mp4)

*상자는 모델이 보는 범위입니다. 마지막 턴에는 이름이 그 밖으로 밀려나 있습니다.*

![기록에서 로그까지 한 턴의 흐름](../assets/diagram-chat-turn.png)

*모델은 호출 사이에 아무것도 기억하지 않습니다.*

![자르면 잊고 고정하면 기억하는 흐름](../assets/diagram-pin-fact.png)

*고정한 사실은 잘려도 남습니다.*

![턴마다 보낸 글자 수와 한도](../assets/fig-history-window.png)

*4번째 턴부터 모델이 보는 글에서 이름이 사라집니다.*

<details><summary>The math (optional)</summary>

한도는 90자입니다. 여섯 턴은 20자와 37자와 59자와 82자와 79자와 78자를 보내고 메시지를 1개와 3개와 5개와 6개와 4개와 5개 남깁니다.

4번째 턴에서 기록은 메시지 7개인데 6개만 들어가므로 첫 메시지 "Hi, my name is Mina."가 빠집니다. 6번째 턴에서 봇은 "I do not know your name."이라고 답합니다.

이름을 system prompt에 고정하면 6번째 턴에서 "Your name is Mina."라고 답합니다.

</details>

## 만들기

가장 새 메시지부터 거꾸로 자르고 답은 단어씩 스트리밍합니다.

```python
def trim_history(messages, max_chars):
    kept, total = [], 0
    for msg in reversed(messages):
        total += len(msg["content"])
        if total > max_chars:
            break
        kept.append(msg)
    return list(reversed(kept))

def stream(reply):
    for word in re.findall(r"\S+\s*", reply):
        yield word
```

`chat_turn`은 자르고 가짜 모델을 부르고 `kept`와 `chars_in`과 `chars_out`과 `latency_ms`가 든 JSON 로그 한 줄을 남깁니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/18-real-world-ai-projects/01-a-chatbot -q
python3 phases/18-real-world-ai-projects/01-a-chatbot/code/main.py
```

## 실제 도구로 보기

`fake_model`을 제공자의 호출로 바꾸고 `stream`을 SSE 응답으로 내보내세요. 제공자들은 streaming 이벤트를 문서로 설명하고 FastAPI는 generator를 스트리밍할 수 있습니다.

Sources: [Claude streaming](https://docs.claude.com/en/docs/build-with-claude/streaming),
[OpenAI text guide](https://platform.openai.com/docs/guides/text),
[FastAPI StreamingResponse](https://fastapi.tiangolo.com/advanced/custom-response/).

## 결과물

`outputs/skill-chat-history-check.md`는 챗 루프가 자르기와 고정한 사실과 streaming과 로그를 갖췄는지 점검합니다.

## 연습 문제

1. `MAX_CHARS`를 200으로 올리고 이름이 더 이상 남지 않는 턴을 찾아보세요.
2. 좋아하는 음료 같은 두 번째 사실을 고정하고 테스트하세요.
3. 답이 100단어를 넘지 않는다는 규칙 테스트를 추가하세요.
