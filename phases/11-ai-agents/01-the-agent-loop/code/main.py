# 레슨 11/01: 함수에서 도구 스키마를 만들고, 가짜 모델이 도구를 부르고 결과를 읽는 에이전트 루프에 단계 제한과 JSONL 로그를 붙인다
import inspect
import json

TEMPS = {"oslo": 3, "rome": 14}  # degrees Celsius in a made-up weather table
TASK = "Which is warmer today, Oslo or Rome?"
JSON_TYPE = {str: "string", int: "integer", float: "number", bool: "boolean"}


def weather(city: str, celsius: bool = False) -> str:
    """Current temperature of a city."""
    c = TEMPS[city.lower()]
    return f"{city}: {c} C" if celsius else f"{city}: {c * 9 / 5 + 32:.1f} F"


def add(a: int, b: int) -> int:
    """Add two whole numbers."""
    return a + b


TOOLS = {f.__name__: f for f in (weather, add)}


def schema(fn) -> dict:
    """What the model is shown about a tool: its name, a one-line description and typed arguments."""
    ps = inspect.signature(fn).parameters
    return {"name": fn.__name__, "description": inspect.getdoc(fn),
            "parameters": {"type": "object", "properties": {n: {"type": JSON_TYPE[p.annotation]} for n, p in ps.items()},
                           "required": [n for n, p in ps.items() if p.default is p.empty]}}


def call(name: str, args: dict) -> str:
    """Check the model's request against the schema, then run it. A bad request becomes text the model can read."""
    if name not in TOOLS:
        return f"error: no tool named {name}"
    s = schema(TOOLS[name])["parameters"]
    for n in s["required"]:
        if n not in args:
            return f"error: missing argument {n}"
    for n, v in args.items():
        want = {"string": str, "integer": int, "number": float, "boolean": bool}[s["properties"][n]["type"]]
        if type(v) is not want:
            return f"error: {n} must be {s['properties'][n]['type']}"
    return str(TOOLS[name](**args))


def scripted_model(messages: list[dict]) -> dict:
    """A fake model: asks for each city once, then answers from what the tool results say."""
    seen = [m["content"] for m in messages if m["role"] == "tool"]
    if len(seen) < 2:
        return {"tool": "weather", "args": {"city": ["Oslo", "Rome"][len(seen)], "celsius": True}}
    temp = {s.split(":")[0]: int(s.split(": ")[1].split()[0]) for s in seen}
    return {"final": f"{max(temp, key=temp.get)} is warmer: {temp}"}


def stuck_model(messages: list[dict]) -> dict:
    return {"tool": "weather", "args": {"city": "Oslo", "celsius": True}}  # asks the same thing forever


def run(task: str, model, max_steps: int = 6, log: list | None = None) -> dict:
    messages = [{"role": "user", "content": task}]
    for step in range(1, max_steps + 1):
        out = model(messages)
        if "final" in out:
            return {"answer": out["final"], "steps": step, "stopped": False}
        obs = call(out["tool"], out["args"])
        messages += [{"role": "assistant", "content": json.dumps(out)}, {"role": "tool", "content": obs}]
        if log is not None:
            log.append({"step": step, "tool": out["tool"], "args": out["args"], "observation": obs})
    return {"answer": "stopped: step limit reached", "steps": max_steps, "stopped": True}


def to_jsonl(log: list) -> str:
    return "\n".join(json.dumps(row) for row in log)


if __name__ == "__main__":
    print(run(TASK, scripted_model, log=(log := [])))
    print(to_jsonl(log))
    print(run(TASK, stuck_model, max_steps=4))
