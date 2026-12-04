# 키와 큐 (Keys and Queues)

> 알맞은 호출자만 들이고 작업자가 죽어도 느린 작업이 사라지지 않게 지킵니다.

**유형:** 만들기   **선수 지식:** 토큰 스트리밍   **시간:** 약 15분

![키와 큐 (Keys and Queues) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

호텔은 손님마다 카드키를 줘요. 프런트는 카드의 사본을 두지 않고 카드가 진짜인지 확인할 방법만 갖고 있어요. 내 방 카드로는 직원 출입문이 열리지 않아요.

느린 일은 주방 주문서와 같아요. 웨이터는 주문서를 쓰고 테이블로 돌아가요. 게시판에 꽂아 둔 주문서는 요리사가 자리를 떠나도 남아요.

## 핵심 용어

- **Hash**: 글을 고정된 길이로 줄인 지문이고 거꾸로 글로 되돌릴 수 없습니다.
- **API key**: 호출자가 자신을 증명하려고 보내는 길고 무작위인 비밀 문자열입니다. 서버는 그 hash만 보관합니다.
- **Background job**: 저장해 두었다가 응답 뒤에 처리하는 느린 일이라서 호출자가 기다리지 않습니다.
- **Lease**: 한 작업자가 작업을 소유하는 시간 제한입니다. 시간이 지나면 작업은 다시 풀립니다.
- **Retry**: 실패한 작업을 다시 돌리는 것이고 허용되는 횟수에 한도가 있습니다.

## 문제

열려 있는 endpoint는 누구나 모델 예산을 쓰게 합니다. 또 1분 걸리는 요청은 연결을 붙들고 있을 수 없습니다. 호출자는 어디서 확인하고 느린 일은 어디서 기다려야 작업자가 죽어도 사라지지 않을까요?

## 개념

실제 AI API는 요청마다 key를 확인하고 느린 일을 큐에 넣으므로 나쁜 호출자 한 명이나 죽은 작업자 한 대가 전체를 무너뜨리지 못합니다.

[![작업자가 3번 작업을 쥔 채 죽고 데이터베이스 큐가 다시 해서 여섯 개를 모두 끝내는 영상](../assets/clip.gif)](../assets/clip.mp4)

*메모리 큐는 작업 2개를 끝내고 멈춥니다. 데이터베이스 큐는 6개를 모두 끝냅니다.*

![401과 403과 200을 가르는 확인 순서](../assets/diagram-keys.png)

*아는 key가 없으면 401입니다. 아는 key지만 권한이 없으면 403입니다.*

![요청이 작업을 저장하고 곧바로 답하는 흐름](../assets/diagram-queue.png)

*작업자는 lease를 걸고 작업을 가져갑니다.*

![작업자가 죽은 뒤 끝낸 작업과 잃은 작업](../assets/fig-crash-survival.png)

*디스크에 적힌 것은 재시작해도 남습니다.*

<details><summary>The math (optional)</summary>

SHA-256 hash는 256비트이고 16진수 64글자로 적으므로 저장된 key는 모두 같은 길이로 보입니다. hash에서 key를 알아내려면 맞는 것이 나올 때까지 key를 하나씩 넣어 봐야 합니다.

작업 6개에 3번에서 죽으면 메모리 큐는 1번과 2번을 끝내고 4개를 잃습니다(2 + 4 = 6). 데이터베이스 큐는 6개 중 6개를 끝냅니다.
3번 작업은 0초에 lease 5초로 가져갔고 재시작은 10초에 일어나며 두 번째 시도에서 성공합니다.

</details>

## 만들기

hash는 `hmac.compare_digest`로 비교합니다. 이 함수는 문자열이 어디서 달라도 같은 시간이 걸립니다.

```python
scope = next((s for k, s in store.items() if key and hmac.compare_digest(k, h)), None)
return 401 if scope is None else 200 if method in SCOPES[scope] else 403
```

작업은 만료 시각과 함께 queued에서 running으로 넘어갑니다. 그 뒤의 `claim`은 그 시각이 지나야 running 작업을 가져갈 수 있습니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/14-ai-backend-and-api-development/03-keys-and-queues -q
python3 phases/14-ai-backend-and-api-development/03-keys-and-queues/code/main.py
```

## 실제 도구로 보기

FastAPI에는 보안 안내서와 응답을 보낸 뒤 일을 돌리는 `BackgroundTasks` 기능이 있습니다. Celery는 프로세스 하나보다 오래 살아야 하는 일을 위한 분산 task queue입니다. 어느 것이든 `simulate`의 crash 시험으로 확인해 보세요.

Sources: [FastAPI security](https://fastapi.tiangolo.com/tutorial/security/),
[FastAPI background tasks](https://fastapi.tiangolo.com/tutorial/background-tasks/),
[Celery documentation](https://docs.celeryq.dev/en/stable/).

## 결과물

`outputs/skill-secure-an-ai-api.md`는 key 보관과 status code와 큐의 생존을 점검합니다.

## 연습 문제

1. key에 `write` 범위를 주고 `POST`가 200을 돌려주는지 확인하세요.
2. `MAX_TRIES`를 1로 바꾸고 3번 작업이 어떻게 되는지 말하세요.
3. `simulate`를 `crash_job=5`로 돌리고 메모리 쪽 개수를 먼저 예측하세요.
