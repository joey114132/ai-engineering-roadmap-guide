---
name: cloud-sizing-check
description: Use when choosing how many cloud instances to run for a service with varying traffic, or when comparing on-demand, reserved and autoscaled setups by cost and dropped requests.
---

# Cloud sizing check

1. Get the load curve for a typical day: the minimum, the average and the peak, in requests per second.
2. Measure what one instance serves. Instances needed are the load divided by that, rounded up.
3. Compare four plans: fixed at peak, fixed at average, autoscaled and reserved base plus autoscaled. Report cost and the share of requests dropped for each.
4. Compute the break-even: reserve an instance only if it is busy more than reserved price divided by on-demand price of the day.
5. State the autoscaler's lag and headroom, since a jump in load is missed once.

Use the provider's current pricing page for prices and say the date. Never reserve for the peak unless it lasts most of the day.
