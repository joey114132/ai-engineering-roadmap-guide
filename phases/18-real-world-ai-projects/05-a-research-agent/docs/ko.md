# 연구 에이전트 (A Research Agent)

> 검색하고 읽고 출처와 함께 메모하고 스스로 멈추며 검증기가 확인할 수 있는 보고서를 쓰는 에이전트를 만듭니다.

**유형:** 만들기   **선수 지식:** 18/04 추천기   **시간:** 약 15분

![연구 에이전트 (A Research Agent) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

연구 에이전트는 도서관 이용증을 가진 학생이고 곁에는 엄격한 선생님이 있어요. 학생은 자료를 찾아 쪽을 읽고 그 쪽의 주소와 인용문 하나를 적어 둬요. 보고서는 그 메모에 있는 것만 되풀이할 수 있고 줄마다 어느 쪽인지 밝혀야 해요.

선생님은 여덟 단계가 지나면 학생을 멈춰 세우고 모든 문장을 메모와 맞춰 봐요. 메모가 받쳐 주지 않는 문장은 지어낸 것으로 표시해요.

## 핵심 용어

- **Agent loop**: 모델이 도구를 고르고 결과를 보고 끝날 때까지 되풀이하는 순환입니다.
- **Step cap**: 한 번의 실행에서 도구를 부를 수 있는 횟수의 고정 상한입니다.
- **Note**: 쪽의 주소와 그 쪽에서 가져온 짧은 인용문을 저장한 기록입니다.
- **Citation check**: 보고서의 모든 줄이 쪽을 밝히고 그 쪽의 저장된 인용문을 되풀이하는지 보는 테스트입니다.
- **Trace**: 에이전트가 거친 모든 단계와 돌아온 결과를 남긴 기록입니다.

## 문제

질문 하나에 여러 쪽의 사실이 필요해요. 에이전트가 끝없이 돌거나 비공개 주소를 가져오거나 읽지도 않은 쪽을 인용하지 못하게 하면서 둘러보게 하려면 어떻게 해야 할까요?

## 개념

제한은 코드가 쥡니다. 모델은 다음 도구만 고르고 읽는 모든 쪽은 믿을 수 없는 데이터입니다.

[![에이전트 한 번의 실행: 검색, 메모가 남는 fetch, 거절된 주소, 그리고 보고서와 검증기](../assets/clip.gif)](../assets/clip.mp4)

*한 쪽에 비공개 주소를 가져오라는 명령이 숨어 있습니다. 관문이 그것을 거절하고 보고서는 읽은 쪽만 인용합니다.*

![검색과 fetch와 메모와 보고서와 검증기](../assets/diagram-agent-flow.png)

*끝나거나 8단계에서 멈춥니다.*

![쪽의 글이 모델을 비공개 주소로 이끌고 관문이 거절하는 흐름](../assets/diagram-injection-refused.png)

*가져온 글은 데이터일 뿐 명령이 아닙니다.*

![질문 다섯 개에서 검증기를 통과하거나 걸린 보고서 줄](../assets/fig-verifier-flags.png)

*욕심 많은 작성기는 출처가 없으면 한 줄을 지어내고 검증기가 그것을 잡습니다.*

<details><summary>The math (optional)</summary>

여기의 웹은 지어낸 쪽 다섯 개여서 모든 숫자를 확인할 수 있습니다. 질문 5개는 각각 3단계로 끝납니다. 검색이 한 번이고 fetch가 두 번입니다.

정직한 작성기는 5개 중 5개를 맞히고 쪽들이 답할 수 없는 질문에는 "not found"라고 답합니다. fetch 하나는 거절됩니다. 쪽의 글이 모델에게 `169.254.169.254`를 가져오라고 시키기 때문입니다.

끝내지 못하는 모델은 정확히 8단계에서 잘립니다. 욕심 많은 작성기로 쓰면 보고서 5개 중 1개에서 줄 1개를 검증기가 잡습니다.

</details>

## 만들기

관문은 웹이 아닌 scheme과 비공개 주소를 거절하고 루프는 상한에서 끝납니다.

```python
def check_url(url):
    p = urlparse(url)
    if p.scheme not in ("http", "https") or not p.hostname:
        raise PermissionError(f"scheme not allowed: {url}")
    try:
        ip = ipaddress.ip_address(p.hostname)
    except ValueError:
        return
    if ip.is_private or ip.is_loopback or ip.is_link_local:
        raise PermissionError(f"private address: {url}")

for _ in range(max_steps):
    action = model(question, history)
    if action[0] == "done":
        break
```

진짜 관문은 이름도 주소로 풀어 봐야 합니다. 공개된 것처럼 보이는 이름이 비공개 주소를 가리킬 수 있기 때문입니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/18-real-world-ai-projects/05-a-research-agent -q
python3 phases/18-real-world-ai-projects/05-a-research-agent/code/main.py
```

## 실제 도구로 보기

실제 에이전트는 가짜 웹을 검색 API로 바꾸고 가짜 모델을 LLM으로 바꿉니다. 단계 상한과 관문과 메모와 검증기는 그대로 둡니다.

Sources: [ReAct paper](https://arxiv.org/abs/2210.03629),
[Model Context Protocol intro](https://modelcontextprotocol.io/docs/getting-started/intro),
[Python ipaddress](https://docs.python.org/3/library/ipaddress.html).

## 결과물

`outputs/skill-research-agent-check.md`는 에이전트가 단계 상한과 fetch 관문과 출처 있는 메모와 검증기를 갖췄는지 점검합니다.

## 연습 문제

1. 모델에게 `file:///etc/passwd`를 가져오라고 시키는 쪽을 추가하고 거절되는지 확인하세요.
2. 답이 두 쪽에 나뉜 여섯 번째 질문을 쓰세요.
3. 가져온 쪽에 없는 인용문도 검증기가 잡게 만드세요.
