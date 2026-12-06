# A Chatbot

> Build a chat loop that owns its history, streams words, logs each turn, and remembers what trimming would forget.

**Type:** Build   **Prerequisites:** 17/01 Prompt Injection and Guardrails   **Time:** ~15 minutes

![Cover illustration for A Chatbot](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A chatbot has no memory. Each time, your app hands the model a stack of the conversation so far, like giving a stranger the last pages of a diary before every question. Pages that do not fit are left out, so a fact on an old page is gone. Writing the fact on a sticky note you always hand over keeps it.

## Key Terms

- **Message history**: the list of earlier messages your app sends to the model with each new question.
- **System prompt**: standing instructions sent with every call, separate from the earlier messages.
- **Context window**: the most text a model can read in one call. Older messages must be dropped to fit.
- **Streaming**: sending a reply to the screen word by word as it is generated.
- **Pinned fact**: a fact the app stores itself and adds to the system prompt on every call.

## The Problem

A user says their name in the first message. Six turns later they ask what it is. Your history limit has dropped that message. What does the bot answer, and how do you fix it?

## The Concept

The model keeps nothing between calls, so your code owns the history, the limit and the log.

[![Message blocks pile up and the window slides past the name](../assets/clip.gif)](../assets/clip.mp4)

*The box is what the model sees. By the last turn the name has slid out of it.*

![One chat turn from history to log](../assets/diagram-chat-turn.gif)

*The model keeps nothing between calls.*

![Trimming forgets and pinning remembers](../assets/diagram-pin-fact.gif)

*A pinned fact survives trimming.*

![Characters sent per turn against the limit](../assets/fig-history-window.gif)

*From turn 4 the name is gone from what the model sees.*

<details><summary>The math (optional)</summary>

The limit is 90 characters. The six turns send 20, 37, 59, 82, 79 and 78 characters, keeping 1, 3, 5, 6, 4 and 5 messages. At turn 4 the history holds 7 messages but only 6 fit, so message 1, "Hi, my name is Mina.", is out. At turn 6 the bot answers "I do not know your name."

With the name pinned in the system prompt, turn 6 answers "Your name is Mina."

</details>

## Build It

Trim from the newest message backwards, then stream the reply a word at a time.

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

`chat_turn` trims, calls the stand-in model, and writes one JSON log line with `kept`, `chars_in`, `chars_out` and `latency_ms`.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/18-real-world-ai-projects/01-a-chatbot -q
python3 phases/18-real-world-ai-projects/01-a-chatbot/code/main.py
```

## Use It

Replace `fake_model` with a provider call and send `stream` through an SSE response. Providers document their streaming events, and FastAPI can stream a generator.

Sources: [Claude streaming](https://docs.claude.com/en/docs/build-with-claude/streaming),
[OpenAI text guide](https://platform.openai.com/docs/guides/text),
[FastAPI StreamingResponse](https://fastapi.tiangolo.com/advanced/custom-response/).

## Ship It

`outputs/skill-chat-history-check.md` reviews a chat loop for trimming, pinned facts, streaming and logging.

## Exercises

1. Raise `MAX_CHARS` to 200 and find the turn where the name stops being kept.
2. Pin a second fact, such as a favourite drink, and test it.
3. Add a rule test that a reply stays under 100 words.
