# 시퀀스 속의 기억 (Memory in Sequences)

> 단순한 순환 신경망이 왜 잊는지 보고 gate와 attention이 신호를 어떻게 살려 두는지 알아봅니다.

**유형:** 만들기   **선수 지식:** 처음부터 만드는 신경망, 합성곱   **시간:** 약 15분

![시퀀스 속의 기억 (Memory in Sequences) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

recurrent network는 문장을 낱말 하나씩 읽으면서 hidden state라는 메모를 계속 들고 다녀요. 줄을 선 학생들에게 쪽지를 넘기는데 학생마다 자기 말로 다시 적는다고 해 보세요. 몇 번 넘기면 처음 내용은 사라져요.

gated cell은 그 쪽지에 자물쇠를 달아서 gate가 무엇을 남길지 정해요. attention은 줄을 건너뛰고 마지막 독자가 앞쪽 낱말을 곧바로 보게 해 줘요.

## 핵심 용어

- **Hidden state**: 순환 신경망이 새 입력을 읽을 때마다 다시 쓰는 메모입니다.
- **RNN**: 시퀀스의 항목마다 같은 단계를 되풀이하면서 hidden state를 넘겨 가는 네트워크입니다.
- **Gate**: 무언가를 얼마나 통과시킬지 나타내는 0과 1 사이의 숫자입니다.
- **LSTM**: 기억 칸 둘레에 forget gate, input gate, output gate를 둔 순환 셀입니다.
- **Attention**: 앞의 모든 항목을 가중치로 한 번에 보는 방법으로 먼 낱말도 한 걸음 거리가 됩니다.

## 문제

"keys ... are"를 쓰려면 모델이 많은 낱말을 건너서 "keys"를 기억해야 합니다. 들고 다니는 메모가 매 단계 다시 쓰이므로 앞쪽 낱말은 흐려집니다. 어떻게 해야 신호가 수십 단계를 살아남을까요?

## 개념

언어에는 긴 기억이 필요하고 해결책은 LSTM 안의 gate와 transformer의 attention이 하는 직접 보기입니다.

[![이른 시점의 신호가 시간이 지나며 얼마나 남는지 보여 주는 곡선 세 개](../assets/clip.gif)](../assets/clip.mp4)

*단순 RNN은 신호를 빠르게 잃고 나머지 둘은 간직합니다.*

![단순 RNN은 매 단계 기억에 곱을 한다](../assets/diagram-rnn-unrolled.gif)

*한 단계마다 절반쯤 남으므로 열두 단계 뒤에는 거의 없습니다.*

![gated cell에는 forget gate, input gate, output gate가 있다](../assets/diagram-gates.gif)

*forget gate가 옛 기억을 얼마나 남길지 정합니다.*

![forget gate 값에 따라 24 단계 뒤에 남는 신호](../assets/fig-forget-gate.gif)

*forget gate가 1에 가까우면 신호가 오래 남습니다.*

<details><summary>The math (optional)</summary>

단순 셀은 `h = tanh(0.5 h + x)`입니다. 크기 1의 신호는 1단계에서 0.762를 남기고 6단계에서 0.022를 남기며 12단계에서 0.0003을 남깁니다.

forget gate 0.95인 gated cell은 1단계에서 0.718이고 12단계에서 0.483이며 24단계에서 약 0.28입니다. 기억은 forget 단계 23번 뒤에 0.31이 남고(0.95를 23번 곱한 값) output gate가 보여 주는 값은 0.28입니다.

attention은 신호가 있는 단계에 점수 6을 주고 나머지에는 0을 주므로 그 단계의 weight는 `e^6 / (e^6 + T - 1)`입니다. T = 24단계에서 0.95이고 한 걸음에 닿습니다. 단순 RNN은 20단계에서 19걸음이 필요합니다.

</details>

## 만들기

두 셀이 같은 신호를 받아 돌아갑니다. gated cell은 줄어드는 weight가 아니라 forget gate를 옛 기억에 곱합니다.

```python
def rnn_run(xs, w=0.5, u=1.0):
    h, out = 0.0, []
    for x in xs:
        h = float(np.tanh(w * h + u * x))
        out.append(h)
    return out

def remembered(run, t, **kw):
    pulse, silent = run([1.0] + [0.0] * (t - 1), **kw), run([0.0] * t, **kw)
    return float(abs(pulse[-1] - silent[-1]))
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/06-deep-learning/03-memory-in-sequences -q
python3 phases/06-deep-learning/03-memory-in-sequences/code/main.py
```

## 실제 도구로 보기

PyTorch에는 gate를 학습하는 `torch.nn.LSTM`이 있습니다. "첫 항목을 그대로 되풀이하기" 과제를 학습시켜 얼마나 멀리까지 기억하는지 비교해 보세요.

Sources: [torch.nn.LSTM](https://docs.pytorch.org/docs/stable/generated/torch.nn.LSTM.html),
[Attention Is All You Need](https://arxiv.org/abs/1706.03762).

## 결과물

`outputs/skill-sequence-memory-check.md`는 시퀀스 모델이 신호를 얼마나 멀리까지 기억하는지 시험합니다.

## 연습 문제

1. `rnn_run`에서 `w=1.0`으로 두고 기억이 어떻게 되는지 설명하세요.
2. `lstm_run`에 `bf=logit(0.99)`를 넣고 24단계에서 `remembered`를 읽으세요.
3. 신호를 시퀀스 한가운데로 옮기고 `remembered`를 예측하세요.
