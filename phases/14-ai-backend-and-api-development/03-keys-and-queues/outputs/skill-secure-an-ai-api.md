---
name: secure-an-ai-api
description: Use when adding API keys to a model endpoint, when deciding between 401 and 403, or when slow model calls should run as background jobs that survive a worker crash.
---

# Secure an AI API

1. Create keys with a secure random generator. Show a key once, store only its hash, and compare hashes with a constant-time function.
2. Reply 401 for a missing or unknown key and 403 for a known key without permission. Name the scope needed in the reply.
3. Put any call slower than a few seconds into a stored queue. Reply at once that the job was accepted, with an id to poll.
4. Give each claimed job a lease. A job whose lease runs out becomes claimable again, up to a fixed number of tries, then is marked dead.
5. Test the crash: kill the worker while it holds a job, restart, and count finished, retried and dead jobs.

Return the key storage choice, the status-code table, the lease length, the try limit and the crash test counts.
