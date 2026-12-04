# 확률과 경우의 수 (Chance and Counting)

> 확률 문제를 두 개의 세기로 바꾸는 법과 잘 맞는 검사도 틀릴 수 있는 이유를 배웁니다.

**유형:** 만들기   **선수 지식:** 고등학교 수준 대수   **시간:** 약 15분

![확률과 경우의 수 (Chance and Counting) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

probability는 원하는 경우의 수를 모든 경우의 수로 나눈 값이에요. 스팸 필터는 스팸을 거의 다 잡으니까 걸러진 메일은 틀림없이 스팸처럼 보여요.

하지만 메일 대부분은 정상 메일이고 필터는 정상 메일도 조금 걸러내요. 걸러진 더미에는 제대로 잡힌 스팸이 조금 있고 잘못 걸린 정상 메일이 많이 있어요. 걸러진 메일 하나를 판단하려면 필터의 적중률을 믿지 말고 그 더미를 직접 세어 보세요.

## 핵심 용어

- **Probability**: 어떤 일이 얼마나 일어날 만한지를 0(절대 아님)부터 1(항상)까지로 나타낸 값입니다.
- **Outcome**: 시행 한 번이 끝나는 방식 하나입니다. 주사위 두 개를 한 번 굴린 결과가 그 예입니다.
- **Combination**: 순서를 따지지 않고 n개 중에서 k개를 고르는 방법입니다.
- **Base rate**: 검사하기 전에 그 일이 얼마나 흔한지입니다. 전체 메일 중 스팸의 비율이 그 예입니다.
- **Conditional probability**: 다른 일이 일어났다는 것을 알 때 어떤 일이 일어날 확률입니다. 걸러졌을 때 스팸일 확률이 그 예입니다.

## 문제

필터는 스팸의 99%와 정상 메일의 5%를 거르고 전체 메일의 2%가 스팸입니다. 메일 하나가 걸러졌습니다. 이 메일이 스팸일 확률은 얼마일까요?

## 개념

많은 AI 시스템이 무언가를 점수 매기거나 걸러내므로 대상이 드물 때 그 표시가 무슨 뜻인지 알아야 합니다.

[![걸러진 메일 중 스팸 비율의 추정이 가라앉는 영상](../assets/clip.gif)](../assets/clip.mp4)

*메일은 하나하나가 무작위라서 추정값은 처음에 흔들리다가 정확한 값 근처에서 가라앉습니다.*

![주사위 두 개를 세어 6분의 1을 얻는 흐름](../assets/diagram-two-counts.png)

*가능한 경우를 세고 모든 경우를 센 다음 나눕니다.*

![메일 만 통을 걸러진 더미로 나눈 모습](../assets/diagram-flagged-pile.png)

*정상 메일이 훨씬 흔하므로 걸러진 메일은 대부분 정상 메일입니다.*

![기본 비율에 따른 걸러진 스팸 비율](../assets/fig-flagged-share.png)

*대상이 드물수록 표시의 의미는 작아지고 필터가 까다로울수록 의미는 커집니다.*

<details><summary>The math (optional)</summary>

probability는 `해당하는 경우 / 전체 경우`입니다. 주사위 두 개의 결과는 36가지이고 합이 7인 경우는 6가지라서 확률은 1/6입니다. n개에서 k개를 고르는 방법은 `comb(n, k) = n! / (k! (n - k)!)`이라서 `comb(5, 2) = 10`이고 `comb(10, 3) = 120`입니다.

메일이 10,000통이면 스팸은 200통이고 그중 198통이 걸러집니다. 정상 메일 9,800통 중에서는 490통이 걸러집니다. 그러면 걸러진 더미는 198 + 490 = 688통이고 스팸 비율은 198 / 688 = 0.2878입니다.

식으로는 `P(스팸 | 걸림) = 0.02 × 0.99 / (0.02 × 0.99 + 0.98 × 0.05)`입니다. 필터가 정상 메일의 0.5%만 걸러내면 비율은 0.8016으로 올라갑니다.

</details>

## 만들기

`comb`는 분수의 윗부분을 곱하고 아랫부분으로 나눕니다. `counts`는 메일 n통을 그려 보고 `bayes`는 같은 답을 확률로 구합니다.

```python
def bayes(prior, tpr, fpr):
    return prior * tpr / (prior * tpr + (1 - prior) * fpr)

def simulate(n, prior, tpr, fpr, seed=0):  # share of spam among flagged mail so far
    ...
```

`simulate`는 seed를 정한 난수 생성기로 무작위 메일을 흘려 보냅니다. 테스트는 그 값이 `bayes`에서 0.03 안으로 가라앉는지 확인합니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/01-mathematics-and-foundations/03-chance-and-counting -q
python3 phases/01-mathematics-and-foundations/03-chance-and-counting/code/main.py
```

## 실제 도구로 보기

표준 라이브러리의 `math.comb`와 `random`이 같은 일을 하고 NumPy는 배열 전체를 한꺼번에 뽑습니다. `comb`를 `math.comb`와 비교해 보세요.

Sources: [Dive into Deep Learning, probability](https://d2l.ai/chapter_preliminaries/probability.html),
[Mathematics for Computer Science](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf).

## 결과물

`outputs/skill-base-rate-check.md`는 검사나 경보에 대한 주장이 대상이 얼마나 드문지를 반영했는지 확인합니다.

## 연습 문제

1. `bayes(0.5, 0.99, 0.05)`를 돌리기 전에 계산해 보고 표시의 의미가 커지는지 작아지는지 말하세요.
2. `count_outcomes(3, ...)`로 주사위 세 개의 합이 10인 경우를 세어 보세요.
3. `simulate`에서 `fpr`을 0.005로 바꾸고 마지막 값을 `bayes`와 비교하세요.
