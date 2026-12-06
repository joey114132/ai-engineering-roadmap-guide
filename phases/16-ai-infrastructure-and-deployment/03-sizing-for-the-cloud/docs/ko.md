# 클라우드 용량 잡기 (Sizing for the Cloud)

> 하루 동안 변하는 트래픽에 기계를 몇 대 빌릴지 정하고 사는 방식마다 비용과 놓친 요청이 얼마인지 봅니다.

**유형:** 만들기   **선수 지식:** API 뒤에 있는 모델과 서버라는 개념   **시간:** 약 15분

![클라우드 용량 잡기 (Sizing for the Cloud) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

피자 가게는 점심에 한밤보다 오븐이 더 필요해요. 오븐을 한 해 동안 빌리면 시간당 값은 싸지만 놀 때도 값을 내요. 시간 단위로 빌리면 시간당 값은 비싸지만 쓸 때만 내요.

쉬지 않는 오븐은 길게 빌리고 붐비는 시간의 오븐은 그때그때 빌리는 것이 알맞은 조합이에요.

## 핵심 용어

- **Instance**: 요청을 처리하려고 빌린 가상 기계 한 대입니다.
- **On demand**: instance가 도는 동안만 시간 단위로 값을 내는 방식입니다.
- **Reserved**: 하루 24시간 값을 내기로 하고 시간당 가격을 낮춘 방식입니다.
- **Autoscaling**: 부하가 변하면 instance를 켜고 끄는 일입니다.
- **Headroom**: 측정한 부하보다 더 얹어 두는 여유 용량입니다.

## 문제

트래픽은 밤에 초당 100개이고 낮 12시에 500개이며 instance 하나가 50개를 처리합니다. 낮 12시에 맞추면 밤새 돈이 낭비되고 평균에 맞추면 낮에 요청의 4분의 1이 넘게 떨어집니다.

## 개념

부하를 따라가고 사라지지 않는 부분만 reserved로 잡습니다.

[![용량이 요청량 곡선을 한 시간 늦게 따라가고 피크 기준 용량은 평평한 영상](../assets/clip.gif)](../assets/clip.mp4)

*autoscaling은 아침에 오르기 시작하는 시간 몇 개를 놓치고 곧 따라잡습니다.*

![autoscaler가 지난 시간의 부하를 읽고 headroom을 더해 instance 수를 정하는 그림](../assets/diagram-autoscaler.gif)

*지난 한 시간에 반응하므로 부하가 갑자기 뛰면 한 번은 놓칩니다.*

![on-demand instance가 피크를 맡고 reserved instance가 항상 켜진 기본분을 맡는 그림](../assets/diagram-reserved-plus-burst.gif)

*하루의 60퍼센트가 넘게 바쁜 것을 reserved로 잡습니다.*

![전략별 비용과 놓친 요청, reserved가 on demand를 이기는 지점을 보여 주는 그림](../assets/fig-cost-and-breakeven.gif)

*평균에 맞추면 싸지만 요청의 27.2퍼센트를 놓칩니다.*

<details><summary>The math (optional)</summary>

instance 하나가 초당 50개를 처리하므로 `n = ceil(부하 × headroom / 50)`입니다. 장난감 가격은 on demand가 시간당 1.0이고 reserved가 0.6입니다.

피크에 맞추면 instance 10대가 필요해서 `10 × 24 × 1.0 = 240`입니다. reserved가 시간 단위 요금을 이기는 조건은 `24 × 0.6 < 24 × u`이고 사용 비율 `u`가 `0.6`을 넘는다는 뜻입니다.

</details>

## 만들기

scaler는 지난 시간의 부하에 headroom 20퍼센트를 얹어 이번 시간을 정합니다. reserved instance는 하루 종일 낮은 가격으로 돕니다.

```python
counts = [max(reserved, need(d[h - 1], headroom)) for h in range(24)]
cost = reserved * 24 * RESERVED + sum(max(0, n - reserved) * ON_DEMAND for n in counts)
dropped = sum(max(0, x - n * CAP) for x, n in zip(d, counts))
```

하루 동안 네 전략의 비용은 240, 120, 143, 123.8이고 놓친 요청은 0, 27.2, 1.9, 1.9퍼센트입니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/16-ai-infrastructure-and-deployment/03-sizing-for-the-cloud -q
python3 phases/16-ai-infrastructure-and-deployment/03-sizing-for-the-cloud/code/main.py
```

## 실제 도구로 보기

AWS와 Azure와 Google Cloud 모두 시간 단위로 사거나 약정해서 할인받는 두 방식을 팝니다. autoscaler도 각각 제공합니다. 실제 가격은 각 가격 페이지에 있으니 `ON_DEMAND`와 `RESERVED`에 넣고 다시 돌려 보세요.

Sources: [AWS EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html),
[AWS EC2 pricing](https://aws.amazon.com/ec2/pricing/),
[Google Cloud compute pricing](https://cloud.google.com/compute/all-pricing),
[Azure pricing](https://azure.microsoft.com/en-us/pricing/).

## 결과물

`outputs/skill-cloud-sizing-check.md`는 서비스의 부하 곡선에 맞춰 용량을 잡고 값을 내는 방식을 비교합니다.

## 연습 문제

1. `headroom`을 1.5로 바꾸고 비용과 놓친 비율을 읽으세요.
2. `RESERVED`를 0.9로 올리고 새 손익분기를 구하세요.
3. reserved를 2대 대신 3대로 잡고 청구액이 내려가는지 올라가는지 말하세요.
