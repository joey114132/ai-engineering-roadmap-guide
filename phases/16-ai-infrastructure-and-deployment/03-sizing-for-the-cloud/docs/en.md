# Sizing for the Cloud

> Pick how many machines to rent for a day of changing traffic, and see what each way of buying them costs and drops.

**Type:** Build   **Prerequisites:** a model behind an API, the idea of a server   **Time:** ~15 minutes

![Cover illustration for Sizing for the Cloud](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A pizza shop needs more ovens at lunch than at midnight. It can lease ovens for the whole year, which is cheap per hour but paid even when idle, or rent them by the hour, which costs more per hour but only when used.

The sensible mix is to lease the ovens that never rest and rent extra ones for the rush.

## Key Terms

- **Instance**: one rented virtual machine that serves requests.
- **On demand**: paying by the hour, only while an instance runs.
- **Reserved**: a lower hourly price in return for paying for every hour of the day.
- **Autoscaling**: starting and stopping instances as the load changes.
- **Headroom**: extra capacity kept above the measured load.

## The Problem

Traffic is 100 requests a second at night and 500 at noon, and one instance serves 50. Sizing for noon wastes money all night. Sizing for the average drops over a quarter of noon's requests.

## The Concept

Follow the load, and reserve only the part that never goes away.

[![Capacity follows the demand curve one hour late while peak sizing stays flat](../assets/clip.gif)](../assets/clip.mp4)

*Autoscaling misses part of the morning ramp, then catches up.*

![An autoscaler reads last hour's load, adds headroom and sets the instance count](../assets/diagram-autoscaler.gif)

*It reacts to the past hour, so a jump in load is missed once.*

![On-demand instances cover the peak and reserved instances cover the always-on base](../assets/diagram-reserved-plus-burst.gif)

*Reserve what is busy over 60 percent of the day.*

![Cost and dropped requests per strategy, and the point where reserved beats on demand](../assets/fig-cost-and-breakeven.gif)

*Average sizing is cheap but drops 27.2 percent of requests.*

<details><summary>The math (optional)</summary>

An instance serves 50 requests a second, so `n = ceil(load × headroom / 50)`. The toy prices are 1.0 per hour on demand and 0.6 reserved.

Peak sizing needs 10 instances: `10 × 24 × 1.0 = 240`. A reserved instance beats hourly rent when `24 × 0.6 < 24 × u`, which means a busy share `u` above `0.6`.

</details>

## Build It

The scaler sizes each hour from the previous hour's load with 20 percent headroom. The reserved instances run all day at the lower price.

```python
counts = [max(reserved, need(d[h - 1], headroom)) for h in range(24)]
cost = reserved * 24 * RESERVED + sum(max(0, n - reserved) * ON_DEMAND for n in counts)
dropped = sum(max(0, x - n * CAP) for x, n in zip(d, counts))
```

Over the day, the four strategies cost 240, 120, 143 and 123.8 and drop 0, 27.2, 1.9 and 1.9 percent of requests.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/16-ai-infrastructure-and-deployment/03-sizing-for-the-cloud -q
python3 phases/16-ai-infrastructure-and-deployment/03-sizing-for-the-cloud/code/main.py
```

## Use It

AWS, Azure and Google Cloud sell both ways to buy and offer an autoscaler. Put real prices from their pages into `ON_DEMAND` and `RESERVED` and rerun.

Sources: [AWS EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html),
[AWS EC2 pricing](https://aws.amazon.com/ec2/pricing/),
[Google Cloud compute pricing](https://cloud.google.com/compute/all-pricing),
[Azure pricing](https://azure.microsoft.com/en-us/pricing/).

## Ship It

`outputs/skill-cloud-sizing-check.md` sizes a service for its load curve and compares the ways to pay.

## Exercises

1. Set `headroom` to 1.5 and read the cost and the dropped share.
2. Raise `RESERVED` to 0.9 and find the new break-even.
3. Reserve 3 instead of 2 and say whether the bill falls or rises.
