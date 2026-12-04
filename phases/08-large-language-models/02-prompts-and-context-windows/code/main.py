# 레슨 08/02: 프롬프트를 점수로 비교하는 평가 도구와, 컨텍스트 창에 맞게 대화를 자르는 함수
import re

CASES = [("Paris is the capital of France.", "France"), ("Tokyo is in Japan.", "Japan"), ("Rio de Janeiro is in Brazil.", "Brazil")]
PROMPTS = {
    "bare": "Which country is mentioned? Text: {text}",
    "polite": "Please tell me which country appears in the text. Text: {text}",
    "strict": "Reply with the country name only, no other words.\nText: {text}",
}


def call_model(prompt: str) -> str:
    """A stand-in model: it names the country in a sentence, and gives only the name when told 'only'."""
    country = re.findall(r"France|Japan|Brazil", prompt)[0]
    return country if "only" in prompt else f"The country is {country}."


def score(template: str) -> int:
    """How many cases the prompt gets exactly right."""
    return sum(call_model(template.format(text=t)).strip() == want for t, want in CASES)


def best_prompt() -> str:
    return max(PROMPTS, key=lambda k: score(PROMPTS[k]))


def count(text: str) -> int:
    return len(text.split())  # shortcut: words stand in for tokens; use the provider's tokenizer for real limits


def fit(messages: list[dict], budget: int) -> tuple[list[dict], int]:
    """Keep the system message, then the newest messages that still fit. Returns (kept, words used)."""
    system, rest = messages[0], messages[1:]
    used = count(system["content"])
    if used > budget:
        raise ValueError(f"the system message alone is over the budget of {budget}")
    kept = []
    for msg in reversed(rest):
        n = count(msg["content"])
        if used + n > budget:
            break
        kept.append(msg)
        used += n
    return [system] + kept[::-1], used


def chat() -> list[dict]:
    """A chat where an early message holds a fact the last message asks about."""
    msgs = [{"role": "system", "content": "You are terse."}, {"role": "user", "content": "My order number is 4417 ."}]
    msgs += [{"role": "user", "content": f"chat message {i} about something else entirely"} for i in range(10)]
    return msgs + [{"role": "user", "content": "What is my order number ?"}]


def pin(messages: list[dict], note: str) -> list[dict]:
    """Copy a fact into the system message, which fit() never drops."""
    return [{**messages[0], "content": messages[0]["content"] + " " + note}] + messages[1:]


def answer(messages: list[dict]) -> str:
    """A stand-in reader: it can only use what is still in the window."""
    for msg in reversed(messages):
        if hit := re.search(r"order number is (\d+)", msg["content"]):
            return hit.group(1)
    return "I don't know"


if __name__ == "__main__":
    print({k: f"{score(v)}/{len(CASES)}" for k, v in PROMPTS.items()}, "best:", best_prompt())
    kept, used = fit(chat(), 40)
    print(len(kept), "kept,", used, "words:", answer(kept))
    kept, used = fit(pin(chat(), "Customer order number is 4417 ."), 40)
    print("pinned:", answer(kept))
