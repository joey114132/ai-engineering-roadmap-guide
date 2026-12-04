# 레슨 18/01: 기록을 직접 들고 자르는 챗봇 한 판: 가짜 모델, 단어 스트리밍, JSON 로그, 고정한 사실
import json
import re
import time

MAX_CHARS = 90
TURNS = ["Hi, my name is Mina.", "I like tea.", "What is a token?", "Why is the sky blue?", "Name a fruit.", "What is my name?"]


def trim_history(messages: list[dict], max_chars: int) -> list[dict]:
    """Keep the newest messages that fit in max_chars. The system prompt is sent separately."""
    kept, total = [], 0
    for msg in reversed(messages):
        total += len(msg["content"])
        if total > max_chars:
            break
        kept.append(msg)
    return list(reversed(kept))


def fake_model(system: str, history: list[dict]) -> str:
    """A stand-in LLM with no memory of its own: it only sees the system prompt and the history it is sent."""
    last = history[-1]["content"]
    if "what is my name" in last.lower():
        found = re.search(r"my name is (\w+)", system + " " + " ".join(h["content"] for h in history))
        return f"Your name is {found.group(1)}." if found else "I do not know your name."
    return "Short answer coming up." if "?" in last else "Noted."


def stream(reply: str):
    """Yield the reply a word at a time, as an SSE endpoint would."""
    for word in re.findall(r"\S+\s*", reply):
        yield word


def chat_turn(history: list[dict], text: str, pin: bool, facts: dict, turn: int) -> dict:
    """One turn: store the message, trim, call the model, log a JSON line. Facts are pinned into the system prompt."""
    t0 = time.perf_counter()
    history.append({"role": "user", "content": text})
    if pin and (name := re.search(r"my name is (\w+)", text)):
        facts["name"] = name.group(1)
    system = "Be brief." + (f" my name is {facts['name']}." if "name" in facts else "")
    kept = trim_history(history, MAX_CHARS)
    reply = "".join(stream(fake_model(system, kept)))
    history.append({"role": "assistant", "content": reply})
    chars_in = sum(len(x["content"]) for x in kept)
    line = json.dumps(dict(turn=turn, kept=len(kept), chars_in=chars_in, chars_out=len(reply), latency_ms=round((time.perf_counter() - t0) * 1000, 3)))
    return dict(turn=turn, user=text, reply=reply, kept=len(kept), chars_in=chars_in, log=line)


def run_demo(pin: bool) -> list[dict]:
    history, facts = [], {}
    return [chat_turn(history, t, pin, facts, i + 1) for i, t in enumerate(TURNS)]


if __name__ == "__main__":
    for pin in (False, True):
        print("pinned" if pin else "plain ", [(r["kept"], r["reply"]) for r in run_demo(pin)][-1])
