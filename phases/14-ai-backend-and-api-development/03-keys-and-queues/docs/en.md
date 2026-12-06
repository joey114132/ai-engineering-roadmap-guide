# Keys and Queues

> Let only the right callers in, and keep slow work from being lost when a worker dies.

**Type:** Build   **Prerequisites:** Streaming Tokens   **Time:** ~15 minutes

![Cover illustration for Keys and Queues](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A hotel gives each guest a key card. The desk keeps no copy, only a way to check that a card is real. A card for your room is turned away at the staff door.

Slow work is like a kitchen ticket. The waiter writes it and returns to the table. A ticket pinned to a board survives if the cook walks off.

## Key Terms

- **Hash**: a fixed-length fingerprint of a text that cannot be turned back into the text.
- **API key**: a long random secret a caller sends to prove who it is. The server keeps only its hash.
- **Background job**: slow work that is saved and done after the reply, so the caller is not kept waiting.
- **Lease**: a time limit during which one worker owns a job. If the limit passes, the job is free again.
- **Retry**: running a failed job again, with a limit on how many tries are allowed.

## The Problem

An open endpoint lets anyone spend your model budget. And a request that takes a minute cannot hold a connection open. Where do you check the caller, and where does slow work wait so a crash does not lose it?

## The Concept

Real AI APIs check a key on every request and push slow work into a queue, so one bad caller or one crashed worker does not take everything down.

[![A worker dies holding job 3; the database queue retries it and finishes all six](../assets/clip.gif)](../assets/clip.mp4)

*The memory queue ends with 2 jobs done. The database queue ends with all 6.*

![The checks that decide 401, 403 or 200](../assets/diagram-keys.gif)

*No known key is 401. A known key without permission is 403.*

![A request saves a job and replies at once](../assets/diagram-queue.gif)

*The worker claims the job with a lease.*

![Jobs finished or lost after a worker crash](../assets/fig-crash-survival.gif)

*What is written to disk survives a restart.*

<details><summary>The math (optional)</summary>

A SHA-256 hash is 256 bits, written as 64 hexadecimal characters, so every stored key looks the same length. Guessing a key from its hash means trying keys until one matches.

With 6 jobs and a crash on job 3, memory finishes jobs 1 and 2 and loses 4 (2 + 4 = 6). The database finishes 6 of 6. Job 3 is claimed at 0 s with a 5 s lease, the restart happens at 10 s, and its second try succeeds.

</details>

## Build It

Compare hashes with `hmac.compare_digest`, which takes the same time wherever the strings differ.

```python
scope = next((s for k, s in store.items() if key and hmac.compare_digest(k, h)), None)
return 401 if scope is None else 200 if method in SCOPES[scope] else 403
```

A job moves from queued to running with an expiry time. A later `claim` may take a running job only after that time.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/14-ai-backend-and-api-development/03-keys-and-queues -q
python3 phases/14-ai-backend-and-api-development/03-keys-and-queues/code/main.py
```

## Use It

FastAPI has a security guide and a `BackgroundTasks` feature that runs work after the reply is sent. Celery is a distributed task queue for work that must outlive one process. Check any of them against the crash test from `simulate`.

Sources: [FastAPI security](https://fastapi.tiangolo.com/tutorial/security/),
[FastAPI background tasks](https://fastapi.tiangolo.com/tutorial/background-tasks/),
[Celery documentation](https://docs.celeryq.dev/en/stable/).

## Ship It

`outputs/skill-secure-an-ai-api.md` checks key storage, status codes and queue survival.

## Exercises

1. Give a key the `write` scope and confirm `POST` returns 200.
2. Set `MAX_TRIES` to 1 and say what happens to job 3.
3. Run `simulate` with `crash_job=5` and predict the memory count first.
