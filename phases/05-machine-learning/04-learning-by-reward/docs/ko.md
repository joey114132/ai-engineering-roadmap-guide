# 보상으로 배우기 (Learning by Reward)

> reinforcement learning은 답안지 없이 보상만으로 에이전트가 할 일을 배우는 것입니다.

**유형:** 만들기   **선수 지식:** 직선을 맞추고 경계를 긋기   **시간:** 약 20분

![보상으로 배우기 (Learning by Reward) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

강아지를 훈련하는 일을 떠올려 보세요. 재주를 설명해 주지는 않아요. 강아지가 이것저것 해 보고 간식이 어떤 시도가 좋았는지 알려 줘요. 여러 번 하다 보면 간식으로 이어진 행동을 되풀이해요.

reinforcement learning도 같아요. 에이전트가 행동하면 세상이 새 상황과 보상으로 답하고 에이전트는 앞으로의 보상이 커지도록 고쳐 가요.

## 핵심 용어

- **Agent**: 행동을 고르는 학습자입니다.
- **Reward**: 행동 뒤에 세상이 주는 숫자입니다.
- **Q-value**: 어떤 상태에서 어떤 행동을 했을 때 기대되는 앞으로의 보상 총합입니다.
- **Discount (gamma)**: 한 걸음 뒤의 보상이 지금 얼마의 값인지 정합니다.
- **Exploration**: 더 나은 것을 찾으려고 가끔 무작위로 행동해 보는 일입니다.

## 문제

칸 여섯 개가 한 줄로 이어진 복도가 있습니다. 에이전트는 왼쪽 끝에서 시작하고 보상은 오른쪽 끝에 있습니다. 벽에서 왼쪽으로 가면 아무 일도 없습니다. 에이전트는 이 모든 것을 모르는 채로 가장 짧은 길을 찾아야 합니다.

## 개념

Q-learning은 Q-value 표를 가지고 있습니다. 한 번 움직일 때마다 방금 본 보상에 다음 칸의 최고 값을 더한 쪽으로 항목 하나를 조금 옮깁니다.

[![에피소드가 최단 걸음으로 줄고 Q 값이 목표에서부터 번지는 영상](../assets/clip.gif)](../assets/clip.mp4)

*첫 에피소드는 26걸음을 헤맵니다. 7번째 에피소드에서는 5걸음으로 걷고 값이 목표에서 뒤쪽으로 번집니다.*

![에이전트와 세상이 주고받는 고리](../assets/diagram-reward-loop.png)

*한 번 움직일 때마다 새 칸과 보상이 돌아옵니다.*

![Q-learning 갱신 네 단계](../assets/diagram-q-update.png)

*갱신은 Q-value를 보상으로 만든 목표 쪽으로 옮깁니다.*

![에피소드별 걸음 수와 학습된 값](../assets/fig-steps-and-values.png)

*무작위 걷기는 평균 26걸음이 듭니다. 학습된 값은 gamma의 남은 걸음 수 제곱과 맞아떨어집니다.*

<details><summary>The math (optional)</summary>

갱신식은 Q(s, a)에 alpha 곱하기 (r + gamma 곱하기 다음 칸의 최고 Q - Q(s, a))를 더하는 것입니다.

gamma가 0.9일 때 0번 칸에서 보상은 다섯 번째 움직임에 오므로 네 번 할인됩니다. 값은 0.9의 4제곱인 약 0.66 근처로 자리 잡습니다.

</details>

## 만들기

환경은 두 줄입니다. 움직이고 벽에서 막히고 목표에서 보상을 줍니다.

```python
s2 = min(max(s + (1 if a else -1), 0), GOAL)
return s2, float(s2 == GOAL), s2 == GOAL
```

학습은 움직일 때마다 갱신 한 번입니다.

```python
Q[s, a] += alpha * (r + gamma * Q[s2].max() * (not done) - Q[s, a])
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/05-machine-learning/04-learning-by-reward -q
python3 phases/05-machine-learning/04-learning-by-reward/code/main.py
```

## 실제 도구로 보기

실제 프로젝트는 환경에 Gymnasium을 쓰고 알고리즘에 Stable-Baselines3 같은 라이브러리를 씁니다. 그 에이전트도 같은 고리를 돕니다. 행동하고 보상을 보고 갱신합니다.

Sources: [Gymnasium documentation](https://gymnasium.farama.org/).

## 결과물

`outputs/skill-reward-check.md`는 보상이 의도한 곳으로 이끄는지 점검합니다.

## 연습 문제

1. `gamma`를 0.5로 바꾸고 Q-value를 읽으세요. 먼 칸은 왜 거의 가치가 없어 보일까요?
2. `eps`를 1.0으로 바꾸세요. 학습된 정책이 달라질까요? 걷는 길은 짧아질까요?
3. 보상을 3번 칸으로 옮기고 다시 돌리세요. 어느 칸이 바뀔까요?
