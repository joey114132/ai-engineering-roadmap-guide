# 모델 허브와 서버 (Model Hubs and Servers)

> 정확한 모델 버전을 내려받고 여러 사람이 쓰는 동안 GPU를 놀리지 않는 방법을 만들어 봅니다.

**유형:** 만들기   **선수 지식:** 체인과 그래프   **시간:** 약 15분

![모델 허브와 서버 (Model Hubs and Servers) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

model hub는 판본을 모아 둔 도서관이에요. 브랜치 이름은 "최신 판본"을 뜻하고 commit id는 정확히 한 번 인쇄된 책 한 권을 가리켜요.

model server는 의자가 몇 개 없는 카페와 같아요. 한 팀이 모두 같이 나가야 한다면 빨리 먹은 사람은 가장 느린 사람이 끝날 때까지 놀아요. 좋은 카페는 의자가 하나 비는 순간 기다리던 손님을 앉혀요.

## 핵심 용어

- **Hub**: 모델 파일을 버전이 붙은 폴더에 모아 두고 프로그램이 내려받게 해 주는 웹사이트입니다.
- **Commit id**: 그 파일들의 저장된 버전 하나를 정확히 가리키는 코드입니다. 절대 바뀌지 않습니다.
- **Slot**: 실행 중인 batch에서 모델이 답 하나를 쓰는 자리 하나입니다.
- **Continuous batching**: batch 전체가 끝나기를 기다리지 않고 답이 끝나는 순간 서버가 그 slot을 다시 채우는 방식입니다.
- **KV cache**: 모델이 이미 읽은 내용을 담아 두는 메모리라서 새 token마다 다시 읽지 않아도 됩니다.

## 문제

사용자 여섯 명이 길이가 서로 다른 답을 요청합니다. 세 명씩 고정된 묶음으로 일하는 서버는 짧은 답이 긴 답을 기다리게 만듭니다. 같은 GPU로 더 빨리 끝내려면 어떻게 해야 할까요?

## 개념

실제 AI 제품은 고정된 모델 하나를 내려받아 많은 사용자에게 서비스하므로 놀고 있는 slot은 누군가의 대기 시간이 됩니다.

[![여섯 개의 답이 슬롯 세 개를 채우는 정적 batching과 연속 batching 영상](../assets/clip.gif)](../assets/clip.mp4)

*같은 여섯 답이 정적 batching에서는 15단계에 끝나고 연속 batching에서는 9단계에 끝납니다.*

![브랜치 이름이 고정된 commit id로 이어지는 흐름](../assets/diagram-hub.png)

*브랜치가 아니라 commit id를 고정합니다.*

![scheduler가 slot을 다시 채우고 KV block을 나눠 주는 흐름](../assets/diagram-server.png)

*scheduler는 매 단계 일합니다.*

![답마다 끝나는 단계와 KV 메모리 사용량 비교](../assets/fig-latency-and-memory.png)

*짧은 답은 일찍 나가고 block은 메모리를 덜 잡습니다.*

<details><summary>The math (optional)</summary>

길이가 8과 2와 2와 7과 2와 2 token인 답이 slot 세 개를 씁니다. 정적 batch는 가장 긴 답에서 끝나므로 8 + 7 = 15단계가 걸립니다. 연속 batching은 9단계에 끝납니다.

busy share는 일한 양을 slot 단계 수로 나눈 값입니다. 23 / (15 × 3) = 51%이고 연속 batching은 23 / (9 × 3) = 85%입니다.

KV cache는 답마다 8칸을 잡으면 6 × 8 = 48칸입니다. 크기 2인 block은 4 + 1 + 1 + 4 + 1 + 1 = 12개가 필요하므로 23칸을 쓰는 데 24칸을 잡습니다.

</details>

## 만들기

같은 repo를 다시 push하면 브랜치는 움직이지만 옛 commit id는 여전히 옛 파일을 돌려줍니다.

```python
def pull(self, repo, ref="main"):
    cid = self.branches.get((repo, ref), ref)
    return cid, self.commits[(repo, cid)]
```

연속 scheduler는 빈 slot을 채우고 한 단계 나아간 뒤 답이 끝난 slot을 비웁니다.

```python
while waiting or running:
    while waiting and free:
        running[waiting.pop(0)] = [free.pop(0), t, 0]
    t += 1
    for i in list(running):  # a reply that reaches its length leaves
        ...
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/12-ai-frameworks-and-libraries/02-model-hubs-and-servers -q
python3 phases/12-ai-frameworks-and-libraries/02-model-hubs-and-servers/code/main.py
```

## 실제 도구로 보기

Hugging Face는 대표적인 model hub이고 `huggingface_hub`로 Python에서 내려받습니다. Transformers는 `pipeline` 호출 하나로 사전 학습된 모델을 불러옵니다. vLLM은 PagedAttention과 continuous batching으로 GPU에서 서비스합니다.
Ollama는 quantized 모델을 노트북에서 실행합니다. vLLM의 scheduler를 `continuous`와 비교해 보세요.

Sources: [Hugging Face Hub documentation](https://huggingface.co/docs/hub/index),
[Transformers documentation](https://huggingface.co/docs/transformers/index),
[PagedAttention paper](https://arxiv.org/abs/2309.06180), [Ollama](https://ollama.com/).

## 결과물

`outputs/skill-pick-a-model-server.md`는 모델 버전을 고정하고 노트북 실행기와 GPU 서버 중 무엇을 쓸지 고릅니다.

## 연습 문제

1. `SLOTS`를 2로 바꾸고 실행하기 전에 두 합계를 예측하세요.
2. 여섯 답의 길이를 모두 같게 하고 두 batching이 왜 비기는지 말하세요.
3. 두 번째 push 뒤에 브랜치로 pull하면 어느 파일이 오는지 말하세요.
