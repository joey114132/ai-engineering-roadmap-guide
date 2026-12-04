# 추적과 버전 관리 (Track and Version)

> 학습 실행을 전부 기록하고 모델마다 정확한 바이트로 이름을 붙여 최고의 모델을 찾고 다시 만듭니다.

**유형:** 만들기   **선수 지식:** gradient descent로 학습하는 반복문   **시간:** 약 15분

![추적과 버전 관리 (Track and Version) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

케이크를 구우면서 매번 오븐 온도를 바꾸면 세 번째가 제일 좋았다는 기억만으로는 부족해요. 결과 옆에 온도를 적어 두지 않았다면 다음 주에 같은 케이크를 다시 구울 수 없어요.

tracking은 모델 실행을 위한 그 공책이에요. versioning은 다 구운 케이크에 붙이는 라벨이에요. 라벨은 재료 전체의 fingerprint라서 한 꼬집만 달라져도 새 라벨이 생겨요.

## 핵심 용어

- **Run**: 한 가지 설정으로 한 번 해 보는 학습 시도입니다.
- **Experiment tracking**: 실행마다 설정과 사용한 데이터와 얻은 점수를 적어 두는 일입니다.
- **Hash**: 바이트에서 계산한 짧은 fingerprint입니다. 같은 바이트는 늘 같은 hash를 내고 조금만 바뀌어도 다른 hash가 나옵니다.
- **Model registry**: 저장한 모델마다 이름과 번호 붙은 버전을 주는 목록입니다.
- **Reproducible**: 같은 설정과 같은 데이터로 다시 돌렸을 때 같은 결과가 나오는 성질입니다.

## 문제

월요일에 learning rate 여섯 개를 시도해서 제일 좋은 것을 골랐습니다. 금요일에 동료가 어떤 설정이 이겼고 어떤 데이터를 썼는지 묻습니다. 기록이 없으면 아무도 대답할 수 없고 같은 이름으로 덮어쓴 모델 파일은 예전 것과 똑같아 보입니다.

## 개념

모델은 어떤 실행이 만들었는지 말할 수 있고 다시 만들 수 있어야 쓸모가 있습니다.

[![학습 실행 여섯 개가 차례로 그려지고 최고 실행이 주황색이 되는 영상](../assets/clip.gif)](../assets/clip.mp4)

*실행 여섯 개가 하나씩 학습합니다. 지금까지의 최고 loss가 갱신되고 마지막 실행은 폭발합니다.*

![학습하고 기록하고 저장한 뒤 최고 실행을 고르는 흐름](../assets/diagram-run-log.png)

*끝난 실행마다 한 줄이 추가되므로 최고 실행은 조회로 찾습니다.*

![fingerprint가 다른 weights 파일 둘이 버전 1과 2가 된다](../assets/diagram-content-version.png)

*글자 하나를 바꾸면 fingerprint가 바뀌어서 새 버전이 생깁니다.*

![learning rate 여섯 개의 loss 곡선과 최종 loss](../assets/fig-sweep.png)

*기록에는 그림에 필요한 것이 다 있습니다. lr 0.5가 이기고 lr 1.2는 발산합니다.*

<details><summary>The math (optional)</summary>

모델은 `y = w*x + b`이고 loss는 `mean((w*x + b - y)^2)`입니다. gradient descent는 `lr`이 `2 / λmax`보다 작을 때만 안정합니다. `λmax`는 loss의 가장 큰 curvature입니다.

이 데이터에서 `λmax`는 2.10이라 한계는 0.95입니다. lr 0.9에서는 loss가 4.89에서 0.014로 내려갑니다. lr 1.2에서는 3e11 근처에서 끝납니다.

</details>

## 만들기

실행마다 JSON 한 줄을 남기고 최고 실행은 그 줄들의 최솟값입니다.

```python
def log_run(path, params, metrics, data):
    with Path(path).open("a") as f:
        f.write(json.dumps({"params": params, "metrics": metrics, "data": data}) + "\n")

def best_run(path, metric="loss"):
    return min(read_runs(path), key=lambda r: r["metrics"][metric])
```

버전은 바이트의 hash입니다. 같은 바이트는 새 버전이 아닙니다.

```python
def add(self, name, blob):
    versions = self.models.setdefault(name, [])
    h = digest(blob)
    if h not in versions:
        versions.append(h)
    return versions.index(h) + 1
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/15-mlops-and-llmops/01-track-and-version -q
python3 phases/15-mlops-and-llmops/01-track-and-version/code/main.py
```

## 실제 도구로 보기

MLflow tracking은 실행마다 params와 metrics를 기록하고 DVC는 데이터와 모델 파일을 hash로 버전 관리합니다. 두 도구의 실행 목록과 파일 hash를 여러분의 `runs.jsonl` 및 `Registry`와 비교해 보세요.

Sources: [MLflow tracking](https://mlflow.org/docs/latest/ml/tracking/), [DVC get started](https://dvc.org/doc/start).

## 결과물

`outputs/skill-run-log-check.md`는 프로젝트에서 빠진 실행 기록과 버전이 없는 모델 파일을 점검합니다.

## 연습 문제

1. 기록된 실행의 params로 `train(**params)`를 호출하고 기록된 loss와 같은지 확인하세요.
2. `make_data`의 숫자 하나를 바꾸고 기록의 데이터 hash가 바뀌는지 확인하세요.
3. 값이 클수록 좋은 metric도 `best_run(path, metric)`이 다루게 만드세요.
