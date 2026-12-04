# Streaming Tokens

> Show a model's answer as it is written, and learn the two wire formats that carry it.

**Type:** Build   **Prerequisites:** A Model Behind REST   **Time:** ~15 minutes

![Cover illustration for Streaming Tokens](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A chef can hold a whole meal until it is ready, or send each dish out as it finishes. The meal takes the same time either way, but the diner served early starts eating sooner.

A model writes its answer one small piece at a time. Streaming sends each piece the moment it exists, so the reader starts reading almost at once.

## Key Terms

- **Token**: one small piece of text that a model produces at a time, often a word or part of one.
- **First-token wait**: the time until the reader sees the first piece of the answer.
- **Server-Sent Events**: a one-way stream of text events from a server to a browser over an ordinary web request.
- **WebSocket**: a connection that stays open so both sides can send messages at any moment.
- **Frame**: one message on a WebSocket, with a small header that says its type and length.

## The Problem

A long answer takes seconds. A page that waits for the last token shows a blank box all that time. How does the server send pieces as they appear, and how does the browser rebuild them when the network cuts them in odd places?

## The Concept

Real chat products stream every answer, so the first-token wait, not the total time, is what a user feels.

[![The same answer shown all at once or token by token](../assets/clip.gif)](../assets/clip.mp4)

*Streaming shows text at 0.35 s. Waiting for the whole answer shows it at 1.30 s.*

![A token travels from the model to the screen as a server-sent event](../assets/diagram-sse.png)

*Each event ends with a blank line.*

![The WebSocket handshake](../assets/diagram-handshake.png)

*Both sides agree on a key, then send frames.*

![Seconds until the reader sees text, with and without streaming](../assets/fig-first-token-wait.png)

*Longer answers cost more to wait for. Streaming does not.*

<details><summary>The math (optional)</summary>

Say the model needs 0.3 s before the first token and 0.05 s for each token after that. With n tokens, the first token appears at 0.3 + 0.05 = 0.35 s, and the whole answer exists at 0.3 + 0.05 n.

For n = 20 that is 1.30 s, so streaming shows text after 0.35 / 1.30 = 27% of the wait. For n = 100 the whole answer takes 5.30 s while the first token still appears at 0.35 s.

</details>

## Build It

An event is `data: ` plus the text and a blank line. The parser keeps a buffer, so a cut in the middle of an event only delays it.

```python
def parse_sse(chunks):
    buf = b""
    for chunk in chunks:
        buf += chunk
        while b"\n\n" in buf:
            event, buf = buf.split(b"\n\n", 1)
            ...
```

The WebSocket accept key is a hash of the client's key plus a fixed string. A short text frame is two header bytes and the text.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/14-ai-backend-and-api-development/02-streaming-tokens -q
python3 phases/14-ai-backend-and-api-development/02-streaming-tokens/code/main.py
```

## Use It

Server-Sent Events travel as the `text/event-stream` content type, and browsers read them with `EventSource`. FastAPI documents a WebSocket endpoint and a `StreamingResponse` for sending a body in pieces.

Sources: [MDN server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events),
[RFC 6455](https://www.rfc-editor.org/rfc/rfc6455),
[FastAPI WebSockets](https://fastapi.tiangolo.com/advanced/websockets/),
[FastAPI custom responses](https://fastapi.tiangolo.com/advanced/custom-response/).

## Ship It

`outputs/skill-pick-a-streaming-transport.md` chooses between Server-Sent Events and a WebSocket and lists what to test.

## Exercises

1. Send the stream with `sse` and feed `parse_sse` one byte at a time.
2. Raise the per-token time to 0.1 s and recompute the first-token wait.
3. Name one feature that needs a WebSocket.
