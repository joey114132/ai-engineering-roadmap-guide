---
name: design-a-model-endpoint
description: Use when exposing a model over HTTP, when choosing endpoints, request bodies and status codes for a prediction API, or when a client reports confusing errors from one.
---

# Design a model endpoint

1. Name the resource a caller creates, such as a prediction, and give it one `POST` path and one `GET` path by id.
2. Write the request body as JSON with named fields. Say which fields are required and their types.
3. Validate before the model runs. Not JSON gives 400. Valid JSON with a wrong shape gives 422, with the field named.
4. Assign codes: 201 for created with a location, 200 for read, 404 for unknown path or id, 405 for a known path with the wrong method.
5. Test the handler as a plain function first, then once over a real socket.

Return a table of method, path, body, success code and error codes. Every error reply must say what the caller should change.
