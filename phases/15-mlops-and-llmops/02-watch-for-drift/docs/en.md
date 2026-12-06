# Watch for Drift

> Compare live inputs to training inputs and raise an alert before the answers quietly get worse.

**Type:** Build   **Prerequisites:** probability basics, a model behind an API   **Time:** ~15 minutes

![Cover illustration for Watch for Drift](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A chef tunes a soup on summer tomatoes. In winter the tomatoes taste different, but the chef keeps the same recipe, so every bowl drifts off.

Monitoring is tasting each delivery crate and comparing it with the summer ones. A model has the same weakness. When its inputs move away from its training data, its answers slip, and true answers arrive too late to warn you.

## Key Terms

- **Drift**: a change in what the model receives compared with what it was trained on.
- **Reference data**: a sample from training time that live requests are compared against.
- **PSI**: a score for how far one distribution moved from another. Zero means identical, and bigger means further apart.
- **Alert threshold**: the score above which the monitor raises an alarm.
- **Span**: one timed step of a request, such as "predict", saved with its duration.

## The Problem

Your model serves requests all day, and nobody checks the numbers it receives. One week a new app version sends values twice as large. The service stays up and returns answers, so no error ever fires.

## The Concept

A monitor turns "the inputs moved" into one number per window of requests.

[![A live histogram slides right of the training histogram while PSI bars pass the line](../assets/clip.gif)](../assets/clip.mp4)

*Live windows slide right of the training shape. PSI bars climb past the dashed line from window 6.*

![Training data and live windows feed PSI, which feeds an alert](../assets/diagram-drift-flow.gif)

*Each window is compared with the same baseline.*

![A request leads to a quick input check and a slow accuracy check](../assets/diagram-input-first.gif)

*Inputs are known at once. Correct answers come later.*

![PSI bars by window and training against live histograms](../assets/fig-psi-by-window.gif)

*Quiet windows stay under 0.04. The shift starts at window 5 and alerts from window 6.*

<details><summary>The math (optional)</summary>

Cut the reference into 10 bins at its deciles. With `p` the reference share and `q` the live share per bin, `PSI = sum((q - p) * ln(q / p))`. Each term is never negative, so PSI is never negative.

Window 5 has a mean shift of 0.3 and PSI 0.12. Window 6 has 0.6 and PSI 0.47, over the 0.2 threshold.

</details>

## Build It

PSI bins both samples by the reference's deciles. Values past the edges land in the outer bins, and a floor stops an empty bin from breaking the log.

```python
def shares(xs):
    counts = [0] * bins
    for x in xs:
        counts[bisect.bisect(cuts, x)] += 1
    return [max(c / len(xs), 1e-4) for c in counts]

return sum((q - p) * math.log(q / p) for p, q in zip(shares(ref), shares(live)))
```

A span times one step and logs it even when the step fails.

```python
@contextmanager
def span(log, name):
    t = time.perf_counter()
    try:
        yield
    finally:
        log.append({"span": name, "ms": (time.perf_counter() - t) * 1000})
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/15-mlops-and-llmops/02-watch-for-drift -q
python3 phases/15-mlops-and-llmops/02-watch-for-drift/code/main.py
```

## Use It

Evidently builds drift reports from a reference and a live table, and OpenTelemetry records spans in production. Compare their drift scores and span names with `psi` and `span`.

Sources: [Evidently docs](https://docs.evidentlyai.com/), [OpenTelemetry docs](https://opentelemetry.io/docs/).

## Ship It

`outputs/skill-drift-watch-check.md` reviews a service for missing input monitors, alert thresholds and request timing.

## Exercises

1. Make the shift in `make_stream` `step=0.15` and find the first window that alerts.
2. Keep the mean at 0 but set the live spread to 2 and read the PSI.
3. Wrap `psi` in `span` and print how long one window takes.
