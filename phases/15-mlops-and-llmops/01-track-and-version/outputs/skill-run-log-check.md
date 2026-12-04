---
name: run-log-check
description: Use when a model result cannot be reproduced, when asked which run or data produced a model, or when model files are replaced under the same name.
---

# Run log check

1. Find where runs are recorded. Each run needs its settings, a random seed, the data version or hash, and its metrics. List the runs that lack any of these.
2. Rerun one logged run from its recorded settings. The metric must match. If it does not, say which input is missing.
3. Check that failed or diverged runs are logged too, not deleted.
4. Find saved model files. Each must be identified by a content hash or registry version, not only by a file name. Flag any file that was overwritten in place.
5. Name the best run by the logged metric, and say which model version it produced.

Return the missing fields per run, the reproduction result and the unversioned files. Never invent a missing setting; mark it unknown.
