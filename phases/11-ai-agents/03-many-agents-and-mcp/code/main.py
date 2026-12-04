# 레슨 11/03: MCP 모양의 JSON-RPC 서버와, 그 서버의 도구를 쓰는 작성자와 검토자가 세 라운드 안에 합의하는 구조를 만든다
FACTS = {"tides": "Tides follow the Moon's pull", "rain": "Rain falls from clouds"}
TASK = "Write a note about tides, at most 8 words, that names the Moon."
LIMIT = 8


def find_fact(topic: str) -> str:
    """Look up one short fact about a topic."""
    if topic not in FACTS:
        raise KeyError(f"no fact about {topic}")
    return FACTS[topic]


def count_words(text: str) -> int:
    """Count the words in a text."""
    return len(text.split())


TOOLS = {f.__name__: f for f in (find_fact, count_words)}
ARG = {"find_fact": "topic", "count_words": "text"}  # each tool takes one string, to keep the schema short


def handle(req: dict) -> dict:
    """One JSON-RPC 2.0 request in, one response out. Only tools/list and tools/call are served."""
    base = {"jsonrpc": "2.0", "id": req.get("id")}
    p = req.get("params", {})
    if req.get("method") == "tools/list":
        tools = [{"name": n, "description": f.__doc__, "inputSchema": {"type": "object", "properties": {ARG[n]: {"type": "string"}}, "required": [ARG[n]]}} for n, f in TOOLS.items()]
        return {**base, "result": {"tools": tools}}
    if req.get("method") != "tools/call":
        return {**base, "error": {"code": -32601, "message": f"Method not found: {req.get('method')}"}}
    if p.get("name") not in TOOLS:
        return {**base, "error": {"code": -32602, "message": f"Unknown tool: {p.get('name')}"}}
    try:
        text, bad = str(TOOLS[p["name"]](**p.get("arguments", {}))), False
    except (KeyError, TypeError) as e:  # the tool ran and failed: report it as a result the model can read
        text, bad = f"error: {e}", True
    return {**base, "result": {"content": [{"type": "text", "text": text}], "isError": bad}}


def call_tool(name: str, **arguments) -> str:
    return handle({"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": name, "arguments": arguments}})["result"]["content"][0]["text"]


def critic(draft: str) -> list[str]:
    """Return every broken rule. An empty list means the draft is accepted."""
    problems = []
    if int(call_tool("count_words", text=draft)) > LIMIT:
        problems.append(f"too long: limit is {LIMIT} words")
    if "Moon" not in draft:
        problems.append("missing the word Moon")
    return problems


def scripted_writer(task: str, problems: list[str]) -> str:
    if not problems:
        return "Here is a long friendly note about the sea and its rhythm"
    return call_tool("find_fact", topic="tides")  # feedback arrived, so ask the server for a short fact


def stubborn_writer(task: str, problems: list[str]) -> str:
    return "Here is a long friendly note about the sea and its rhythm"


def refine(task: str, writer, max_rounds: int = 3) -> dict:
    history, problems = [], []
    for rnd in range(1, max_rounds + 1):
        draft = writer(task, problems)
        problems = critic(draft)
        history.append({"round": rnd, "draft": draft, "problems": problems})
        if not problems:
            return {"accepted": True, "rounds": rnd, "history": history}
    return {"accepted": False, "rounds": max_rounds, "history": history}


if __name__ == "__main__":
    print(handle({"jsonrpc": "2.0", "id": 1, "method": "tools/list"})["result"]["tools"][0]["name"], refine(TASK, scripted_writer)["rounds"], refine(TASK, stubborn_writer)["accepted"])
