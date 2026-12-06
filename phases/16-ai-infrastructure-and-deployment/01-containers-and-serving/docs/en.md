# Containers and Serving

> See why a model that answers fast still falls behind under load, and how batching and replicas fix it.

**Type:** Build   **Prerequisites:** a model behind an API, Python basics   **Time:** ~15 minutes

![Cover illustration for Containers and Serving](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A barista grinds beans and wipes the machine before each round, however many cups it makes. Making one cup at a time, the line grows whenever customers arrive faster than that routine allows.

Waiting a few seconds to make several cups at once shares the routine, so the line stays short. A second barista fixes the line by working in parallel. A model server has the same two levers.

## Key Terms

- **Container**: a packaged program with everything it needs, run in isolation from other programs on the machine.
- **Replica**: one running copy of a service, started from the same container image.
- **Batching**: running several requests through the model in one call.
- **Latency**: the time from sending a request to getting its answer.
- **Readiness check**: a test that keeps traffic away from a copy until its model has loaded.

## The Problem

Your model answers one request in 25 ms, so you expect forty requests a second. At sixty a second the line behind it grows without end. Users wait seconds for an answer, although the model never got slower.

## The Concept

Serving is a queue, and batching or more replicas stop it from growing.

[![One-by-one latency climbs while batching and two replicas stay flat](../assets/clip.gif)](../assets/clip.mp4)

*The same requests reach three servers. Only one-by-one climbs, to 4776 ms at the end.*

![An image becomes a container, passes a ready check, then gets traffic](../assets/diagram-image-to-traffic.gif)

*A copy gets requests only after its model has loaded.*

![Requests are grouped into a batch and share one model call](../assets/diagram-batching.gif)

*A batch closes when it is full or after 10 ms.*

![Latency over time for three setups, and requests served by batch size](../assets/fig-latency-and-throughput.gif)

*Two requests per call already serve more than the 60 that arrive each second.*

<details><summary>The math (optional)</summary>

A call with `n` requests costs `20 + 5n` ms, so one request at a time serves `1000 / 25 = 40` per second. That is below the 60 arriving.

With 2 per call the server handles 66.7 per second, and with 8 per call 133. Two replicas one by one serve 80. The 95th percentile latency is 4486 ms one by one, 72 ms batched and 78 ms with two replicas.

</details>

## Build It

The server takes the oldest waiting request, then waits until the batch is full or `max_wait` ms pass. Every request in the batch finishes together.

```python
full = a[i + max_batch - 1] if i + max_batch <= len(a) else math.inf
close = max(t0, min(full, a[i] + max_wait))
j = i
while j < len(a) and j - i < max_batch and a[j] <= close:
    j += 1
done = close + cost(j - i)
```

A replica that is still loading is not free yet, so work goes to the other one.

```python
free = list(ready_at) if ready_at else [0.0] * replicas
r = min(range(len(free)), key=free.__getitem__)
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/16-ai-infrastructure-and-deployment/01-containers-and-serving -q
python3 phases/16-ai-infrastructure-and-deployment/01-containers-and-serving/code/main.py
```

## Use It

Docker builds the image, and Kubernetes keeps replicas running and holds traffic back until a readiness probe passes. Triton's dynamic batcher groups requests like `max_batch`. Compare their settings with `max_batch`, `replicas` and `ready_at`.

Sources: [Docker get started](https://docs.docker.com/get-started/),
[Kubernetes probes](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/),
[Triton model configuration](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/model_configuration.html).

## Ship It

`outputs/skill-serving-check.md` reviews a model service for batching, replica count and readiness settings.

## Exercises

1. Set `max_wait` to 0 with `max_batch=8` and say what changes in the mean batch size.
2. Raise the arrival rate to 100 per second and find which setup still keeps up.
3. Give one replica `ready_at=[3000.0]` and read the first request's latency.
