---
name: drift-watch-check
description: Use when a model's quality may be slipping in production, when planning monitoring for a model service, or when an alert on input data needs a threshold.
---

# Drift watch check

1. Find the reference data: the training or validation sample, stored with a version. If it is missing, say so first.
2. List the input features the service receives. For each, check that live values are compared with the reference by window, using PSI or another distance.
3. Check the alert threshold: who chose it, on what data, and how many false alarms it gave on past clean windows. Do not copy a threshold from another project without testing it.
4. Check for range checks too: values far beyond the training range must be counted, not dropped.
5. Check that each request step is timed and logged, so a slow step can be found.
6. Note that labels arrive late. Say which metric still works before they do.

Return the missing monitors, the thresholds with their evidence, and the first alert you would add. Never claim a model is healthy from uptime alone.
