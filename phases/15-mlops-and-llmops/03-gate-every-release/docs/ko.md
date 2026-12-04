# 릴리스 gate (Gate Every Release)

> 새 모델을 운영 중인 모델과 같은 예시로 채점하고 중요한 곳 어디서든 나빠지면 막습니다.

**유형:** 만들기   **선수 지식:** 정확도와 train/test 분리   **시간:** 약 15분

![릴리스 gate (Gate Every Release) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

학교 급식실이 새 조리사를 쓰기 전에 시험을 봐요. 두 조리사가 같은 요리를 만들면 선생님이 모든 요리를 채점하고 알레르기 없는 요리는 따로 채점해요. 평균이 더 높아도 알레르기 없는 요리를 망치는 조리사는 돌려보내요. 그 요리에 기대는 학생들이 피해를 보기 때문이에요.

release gate는 그 맛 시험을 배포 전에 컴퓨터가 치르는 거예요.

## 핵심 용어

- **Golden set**: 모든 모델을 같은 방식으로 채점하려고 고정해 둔 라벨 붙은 예시 모음입니다.
- **Baseline**: 지금 운영 중인 모델로 모든 후보가 같거나 더 좋아야 하는 기준입니다.
- **Slice**: 드문 입력처럼 공통된 성질을 가진 예시 묶음으로 따로 채점합니다.
- **Release gate**: 후보가 baseline보다 점수가 나쁘면 릴리스를 막는 검사입니다.
- **CI**: 코드나 모델이 바뀔 때마다 검사를 자동으로 돌리는 서버입니다.

## 문제

새 모델이 평균으로는 옛 모델보다 좋아서 금요일에 배포합니다. 새 모델이 이제 틀리는 드문 입력은 일부 사용자에게 가장 중요한 입력입니다. 평균이 그것을 가렸고 릴리스 전에 아무도 rare slice를 보지 않았습니다.

## 개념

gate는 "더 좋아 보인다"를 배포 전에 돌아가는 규칙으로 바꿉니다.

[![후보 세 개가 세 막대 묶음에서 baseline 선과 비교되어 PASS 또는 BLOCKED를 받는 영상](../assets/clip.gif)](../assets/clip.mp4)

*후보 세 개가 차례로 채점됩니다. 자기 baseline 선 아래로 떨어진 막대는 주황색이 되고 그 후보는 막힙니다.*

![후보와 golden set이 gate에 도착해 통과하거나 막히는 흐름](../assets/diagram-release-gate.png)

*gate는 종료 코드를 돌려주므로 CI가 배포를 멈출 수 있습니다.*

![overall은 올랐는데 rare slice 점수는 떨어진 그림](../assets/diagram-average-hides-slice.png)

*overall은 올랐지만 rare slice는 0.738에서 0.625로 떨어졌습니다.*

![baseline과 후보 셋의 overall 및 slice별 정확도](../assets/fig-scores-by-group.png)

*초록 후보만 모든 그룹에서 버팁니다.*

<details><summary>The math (optional)</summary>

golden set은 예시 400개이고 그중 80개가 rare입니다. 예시 하나는 overall 점수를 0.0025 움직이고 rare 점수를 0.0125 움직입니다. gate는 overall에서 0.01, slice마다 0.03의 하락을 허용하므로 예시 하나가 뒤집혀도 막히지 않습니다.

다수에 맞춘 후보는 40개를 고치고 37개를 망가뜨리므로 overall이 3 / 400만큼 오릅니다.

</details>

## 만들기

gate는 baseline과 후보를 같은 행으로 비교하고 어긴 규칙을 모두 나열합니다.

```python
def gate(base, cand, rows, tol=0.01, slice_tol=0.03):
    b, c = scores(base, rows), scores(cand, rows)
    fails = []
    if c["overall"] < b["overall"] - tol:
        fails.append(f"overall {c['overall']:.3f} is below baseline {b['overall']:.3f}")
    return fails + [f"{s} is below baseline" for s in SLICES if c[s] < b[s] - slice_tol]
```

CI에는 종료 코드만 있으면 됩니다. 0이면 pipeline이 계속 갑니다.

```python
def run_ci(base, cand, rows):
    fails = gate(base, cand, rows)
    print("PASS" if not fails else "BLOCKED: " + "; ".join(fails))
    return 1 if fails else 0
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/15-mlops-and-llmops/03-gate-every-release -q
python3 phases/15-mlops-and-llmops/03-gate-every-release/code/main.py
```

## 실제 도구로 보기

GitHub Actions workflow는 pull request마다 `main.py` 같은 스크립트를 돌리고 실패한 종료 코드가 merge를 멈춥니다. 그 job 로그를 `BLOCKED` 줄과 비교해 보세요.

Sources: [GitHub Actions docs](https://docs.github.com/en/actions),
[Google Cloud, MLOps pipelines](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning).

## 결과물

`outputs/skill-release-gate-check.md`는 pipeline에서 빠진 baseline과 slice와 차단 규칙을 점검합니다.

## 연습 문제

1. 기준선 0.4와 1.0을 쓰는 네 번째 후보를 더하고 실행 전에 판정을 예측하세요.
2. `slice_tol`을 `0.15`로 바꾸고 이제 어느 후보가 통과하는지 말하세요.
3. 다수에 맞춘 후보에서 `flips`가 망가졌다고 표시하는 행을 출력하세요.
