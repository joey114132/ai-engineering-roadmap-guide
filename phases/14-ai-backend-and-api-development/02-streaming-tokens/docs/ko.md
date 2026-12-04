# 토큰 스트리밍 (Streaming Tokens)

> 모델의 답을 쓰이는 대로 보여 주고 그것을 나르는 두 가지 전송 형식을 배웁니다.

**유형:** 만들기   **선수 지식:** 모델을 REST 뒤에 두기   **시간:** 약 15분

![토큰 스트리밍 (Streaming Tokens) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

요리사는 식사 전체가 다 될 때까지 붙들고 있을 수도 있고 한 접시가 끝날 때마다 내보낼 수도 있어요. 식사에 걸리는 시간은 어느 쪽이든 같지만 먼저 접시를 받은 손님은 더 일찍 먹기 시작해요.

모델은 답을 작은 조각 하나씩 써요. 스트리밍은 조각이 생기는 즉시 보내서 읽는 사람이 거의 바로 읽기 시작하게 해요.

## 핵심 용어

- **Token**: 모델이 한 번에 만들어 내는 작은 글 조각이고 대개 낱말이나 낱말의 일부입니다.
- **First-token wait**: 읽는 사람이 답의 첫 조각을 보기까지 걸리는 시간입니다.
- **Server-Sent Events**: 평범한 웹 요청 위에서 서버가 브라우저로 글 event를 한 방향으로 흘려보내는 방식입니다.
- **WebSocket**: 연결을 계속 열어 두어 양쪽이 아무 때나 메시지를 보낼 수 있게 하는 방식입니다.
- **Frame**: WebSocket의 메시지 하나이고 종류와 길이를 알려 주는 작은 머리말이 붙습니다.

## 문제

긴 답은 끝나는 데 몇 초가 걸립니다. 마지막 token을 기다리는 화면은 그동안 빈 상자만 보여 줍니다. 서버는 조각이 생기는 대로 어떻게 보내고 네트워크가 엉뚱한 자리에서 자르면 브라우저는 어떻게 다시 맞출까요?

## 개념

실제 채팅 제품은 모든 답을 스트리밍하므로 사용자가 느끼는 것은 전체 시간이 아니라 first-token wait입니다.

[![같은 답이 한꺼번에 나오는 모습과 token 하나씩 나오는 모습](../assets/clip.gif)](../assets/clip.mp4)

*스트리밍하면 0.35초에 글이 보입니다. 답 전체를 기다리면 1.30초에 보입니다.*

![token 하나가 server-sent event로 모델에서 화면까지 가는 길](../assets/diagram-sse.png)

*event는 빈 줄로 끝납니다.*

![WebSocket 악수](../assets/diagram-handshake.png)

*양쪽이 key를 맞춘 다음 frame을 보냅니다.*

![스트리밍 유무에 따라 읽는 사람이 글을 보기까지 걸리는 초](../assets/fig-first-token-wait.png)

*답이 길수록 기다리는 비용이 늘지만 스트리밍은 그렇지 않습니다.*

<details><summary>The math (optional)</summary>

모델이 첫 token 전에 0.3초가 필요하고 그 뒤 token마다 0.05초가 든다고 합시다. token이 n개이면 첫 token은 0.3 + 0.05 = 0.35초에 나오고 답 전체는 0.3 + 0.05 n초에 생깁니다.

n = 20이면 1.30초라서 스트리밍은 기다림의 0.35 / 1.30 = 27% 지점에 글을 보여 줍니다.
n = 100이면 답 전체는 5.30초가 걸려도 첫 token은 여전히 0.35초에 나옵니다.

</details>

## 만들기

event는 `data: `와 글과 빈 줄입니다. 파서는 buffer를 들고 있어서 event 한가운데가 잘려도 늦어질 뿐입니다.

```python
def parse_sse(chunks):
    buf = b""
    for chunk in chunks:
        buf += chunk
        while b"\n\n" in buf:
            event, buf = buf.split(b"\n\n", 1)
            ...
```

WebSocket accept key는 client의 key와 고정된 문자열을 합쳐 hash한 값입니다. 짧은 글 frame은 머리말 2바이트에 글이 붙은 것입니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/14-ai-backend-and-api-development/02-streaming-tokens -q
python3 phases/14-ai-backend-and-api-development/02-streaming-tokens/code/main.py
```

## 실제 도구로 보기

Server-Sent Events는 `text/event-stream` content type으로 전달되고 브라우저는 `EventSource`로 읽습니다. FastAPI는 WebSocket endpoint와 본문을 조각으로 보내는 `StreamingResponse`를 문서로 설명합니다.

Sources: [MDN server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events),
[RFC 6455](https://www.rfc-editor.org/rfc/rfc6455),
[FastAPI WebSockets](https://fastapi.tiangolo.com/advanced/websockets/),
[FastAPI custom responses](https://fastapi.tiangolo.com/advanced/custom-response/).

## 결과물

`outputs/skill-pick-a-streaming-transport.md`는 Server-Sent Events와 WebSocket 중 하나를 고르고 시험할 것을 적어 줍니다.

## 연습 문제

1. `sse`로 스트림을 만들고 `parse_sse`에 한 바이트씩 넣어 보세요.
2. token당 시간을 0.1초로 올리고 first-token wait를 다시 계산하세요.
3. WebSocket이 필요한 기능을 하나 말하세요.
