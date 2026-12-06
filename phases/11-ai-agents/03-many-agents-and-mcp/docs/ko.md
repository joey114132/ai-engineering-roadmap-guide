# 여러 에이전트와 MCP (Many Agents and MCP)

> agent 둘이 라운드 상한 안에서 서로의 일을 점검하게 하고 tool은 표준 서버 뒤에 두어 봅니다.

**유형:** 만들기   **선수 지식:** 기억과 계획   **시간:** 약 15분

![여러 에이전트와 MCP (Many Agents and MCP) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

편집자와 작가를 떠올려 보세요. 작가가 초안을 내면 편집자가 틀린 점을 적고 작가가 고쳐요. 몇 라운드 뒤에 편집자가 좋다고 하거나 마감이 와서 작업이 멈춰요.

tool은 복도에 놓인 공용 공구함과 같아요. 일꾼은 누구나 안에 뭐가 있는지 묻고 하나를 빌려 쓰는데 매번 같은 말로 해요.

## 핵심 용어

- **Multi-agent system**: 각자 맡은 일이 있는 agent 여럿이 서로에게 일을 넘기는 시스템입니다.
- **Critic**: 초안을 적어 둔 규칙과 대조해서 어긴 규칙을 모두 나열하는 agent입니다.
- **Round cap**: 작성자와 critic이 주고받을 수 있는 횟수의 하드 상한입니다.
- **MCP**: Model Context Protocol입니다. agent가 서버의 tool 목록을 보고 부르는 표준 방식입니다.
- **JSON-RPC**: MCP가 쓰는 메시지 형식입니다. 요청마다 method 이름과 id가 있고 응답이 그 id를 싣습니다.

## 문제

글도 쓰고 자기 글도 심사하는 agent 하나는 자기 글을 통과시키기 쉽습니다. 정해진 점검표를 가진 두 번째 agent는 더 많이 잡습니다. 하지만 agent 둘은 끝없이 다툴 수도 있고 팀마다 tool을 이어 붙이는 방식도 다릅니다.

## 개념

상한이 있는 작성자와 critic 루프는 두 번째 의견을 주고 MCP 서버는 모든 agent에게 tool을 찾고 부르는 한 가지 방법을 줍니다.

[![작가 둘이 critic을 만나 하나는 통과하고 하나는 상한에 걸리는 영상](../assets/clip.gif)](../assets/clip.mp4)

*scripted writer는 두 번째 라운드에 통과합니다. stubborn writer는 세 번째 라운드에서 멈춥니다.*

![작성자와 critic](../assets/diagram-writer-critic.gif)

*critic은 피드백을 작성자에게 돌려보냅니다.*

![에이전트가 MCP 서버와 대화하는 모습](../assets/diagram-mcp.gif)

*agent는 먼저 tool 목록을 보고 그다음 하나를 부릅니다.*

![라운드별 문제 수와 응답 세 가지](../assets/fig-rounds-and-replies.gif)

*실패한 tool은 결과이고 없는 tool은 프로토콜 오류입니다.*

<details><summary>The math (optional)</summary>

과제는 달을 언급하고 8낱말 이하인 글입니다. 첫 초안은 12낱말이고 달이 없어서 critic이 문제 2개를 보고합니다.

두 번째 라운드는 `find_fact` tool을 써서 "Tides follow the Moon's pull"을 받습니다. 5낱말이고 달이 있어서 critic이 문제 0개를 보고합니다.

stubborn writer는 첫 초안을 되풀이하므로 3라운드 내내 문제가 2개이고 상한이 멈춰 세웁니다.

JSON-RPC 오류 코드에서 -32601은 method를 찾을 수 없다는 뜻이고 -32602는 잘못된 매개변수라는 뜻이며 MCP는 없는 tool에 이것을 씁니다.

</details>

## 만들기

`handle`은 JSON-RPC 요청 하나를 받아 응답 하나를 돌려줍니다. 실행되었지만 실패한 tool은 `isError`가 켜진 평범한 결과를 돌려주어 모델이 무엇이 잘못됐는지 읽게 합니다.

```python
def handle(req):
    base = {"jsonrpc": "2.0", "id": req.get("id")}
    if req.get("method") == "tools/list":
        return {**base, "result": {"tools": tools}}
    ...  # tools/call: unknown tool -> error -32602, tool failure -> isError True
```

`refine`은 작성자와 critic을 하드 상한과 함께 돌립니다. 모든 라운드를 볼 수 있게 기록을 돌려줍니다.

```python
for rnd in range(1, max_rounds + 1):
    draft = writer(task, problems)
    problems = critic(draft)
    if not problems:
        return {"accepted": True, "rounds": rnd, "history": history}
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/11-ai-agents/03-many-agents-and-mcp -q
python3 phases/11-ai-agents/03-many-agents-and-mcp/code/main.py
```

## 실제 도구로 보기

MCP 명세는 `tools/list`와 `tools/call`을 이 모양으로 정의하므로 명세를 따르는 서버라면 호환되는 agent가 어디서든 쓸 수 있습니다. 우리 응답의 필드를 명세 페이지와 비교해 보세요.

Sources: [MCP tools specification](https://modelcontextprotocol.io/specification/latest/server/tools),
[JSON-RPC 2.0](https://www.jsonrpc.org/specification),
[Model Context Protocol](https://modelcontextprotocol.io).

## 결과물

`outputs/skill-multi-agent-check.md`는 작성자와 critic 구성과 tool 서버에 라운드 상한, 오류 처리, 분명한 tool 설명이 있는지 살펴봅니다.

## 연습 문제

1. `critic`에 쉼표 금지 같은 세 번째 규칙을 더하고 라운드가 어떻게 바뀌는지 보세요.
2. 인자 없이 `count_words`로 `tools/call`을 부르고 어떤 종류의 응답이 오는지 말하세요.
3. scripted writer에 `max_rounds`를 1로 주고 기록에 무엇이 보이는지 말하세요.
