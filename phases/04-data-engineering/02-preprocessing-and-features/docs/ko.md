# 전처리와 특성 (Preprocessing and Features)

> 정리된 표를 시험 행을 엿보지 않고 모델이 쓸 수 있는 숫자로 바꿉니다.

**유형:** 만들기   **선수 지식:** 수집과 정리   **시간:** 약 15분

![전처리와 특성 (Preprocessing and Features) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

preprocessing은 빈칸을 채우고 열들을 같은 눈금으로 맞추는 일이에요. 각 단계는 데이터에서 숫자 하나를 배워요. 빈칸을 채울 가운데 값이 그런 숫자예요.

그 숫자는 연습 문제 행에서만 배우세요. 시험 행까지 섞으면 평균이 시험 쪽으로 움직여서 시험이 연습과 더 닮아 보여요. 그러면 실제로 쓸 때보다 점수가 좋아 보여요.

## 핵심 용어

- **Imputation**: 빈칸을 학습 행의 median 같은 배운 값으로 채우는 일입니다.
- **Standardisation**: 열을 평균 0 퍼짐 1로 옮겨서 모든 열이 같은 눈금을 쓰게 합니다.
- **One-hot encoding**: 범주 하나를 범주마다 예 아니오 열 하나로 바꿉니다.
- **Feature engineering**: 나이 45 이상인지 알려 주는 표시처럼 기존 열로 새 열을 만듭니다.
- **Data leakage**: 시험 행의 정보가 학습에 새어 들어가서 점수가 실제보다 좋아 보이는 일입니다.

## 문제

표에는 열두 명이 있고 나이가 빈 사람이 둘이며 도시는 글자입니다. 모델에는 숫자가 필요합니다. 나누기 전에 스케일하면 시험 행의 나이가 스케일에 몰래 영향을 줍니다. 이 누수 없이 표를 어떻게 준비할까요?

## 개념

먼저 나누고 train 행에서 숫자를 배운 다음 그 숫자를 모든 행에 똑같이 적용합니다.

[![점들이 원래 나이에서 스케일된 나이로 미끄러지는 영상](../assets/clip.gif)](../assets/clip.mp4)

*빈칸은 train median으로 채우고 모든 점은 train 숫자로 스케일됩니다.*

![train에서 배우고 test에 다시 쓰는 흐름](../assets/diagram-fit-on-train.gif)

*test 행은 숫자를 받기만 하고 숫자를 바꾸지 못합니다.*

![원래 열이 특성이 되는 과정](../assets/diagram-columns-to-features.gif)

*원래 열 하나가 모델이 쓸 수 있는 열 하나 이상이 됩니다.*

![train과 test 행의 비교와 정직한 평균과 누수된 평균](../assets/fig-leak-gap.gif)

*모든 행으로 맞추면 test 평균이 -1.93에서 -1.09로 끌려 올라와서 차이가 가려집니다.*

<details><summary>The math (optional)</summary>

표준화는 `z = (x - mean) / std`를 씁니다. mean과 std는 빈칸을 train median으로 채운 뒤 train 행에서 구합니다.

이 분할은 train 9행과 test 3행을 줍니다. train median은 45이고 mean은 45이며 std는 6.73입니다. test 나이는 36과 29와 31이라서 스케일된 평균은 -1.93입니다.

12행 전부로 mean과 std를 구하면 -1.09가 나옵니다. test 행이 실제보다 train에 가까워 보입니다.

</details>

## 만들기

train 행에서 배우고 적용합니다. 같은 함수 두 개가 둘 다에 쓰입니다.

```python
def fit_numeric(x):
    med = np.nanmedian(x)
    filled = np.where(np.isnan(x), med, x)
    return {"median": med, "mean": filled.mean(), "std": filled.std()}

def apply_numeric(p, x):
    return (np.where(np.isnan(x), p["median"], x) - p["mean"]) / p["std"]
```

`transform()`은 스케일된 나이와 train 도시마다 열 하나와 나이 표시를 쌓습니다. 처음 보는 도시는 전부 0이 되고 빈 도시는 train에서 가장 흔한 도시를 받습니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/04-data-engineering/02-preprocessing-and-features -q
python3 phases/04-data-engineering/02-preprocessing-and-features/code/main.py
```

## 실제 도구로 보기

scikit-learn은 이것을 `SimpleImputer`와 `StandardScaler`와 `OneHotEncoder`를 묶은 `ColumnTransformer`로 줍니다. train 분할에만 `fit`을 부르고 둘 다에 `transform`을 부른 다음 `transform()`과 비교해 보세요.

Sources: [scikit-learn preprocessing](https://scikit-learn.org/stable/modules/preprocessing.html),
[common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html).

## 결과물

`outputs/skill-no-leak-preprocessing.md`는 모델을 학습하기 전에 누수를 잡아내는 점검 목록입니다.

## 연습 문제

1. 나이 표시 기준을 40으로 바꾸고 몇 행이 바뀔지 예측하세요.
2. 모든 행에 `fit_numeric`을 부르고 스케일된 test 평균을 `leak_gap`과 비교하세요.
3. test 행에만 Jeju라는 도시를 넣고 `transform()`이 무엇을 돌려주는지 말하세요.
