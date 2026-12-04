# Stage 14: AI backend & API development

A model or a RAG pipeline only becomes a product when other programs can call it. This stage teaches you to wrap what you built in stages 8 to 13 behind a web API that is safe, responsive and testable. It leads into stage 15, where you track and monitor that service, and stage 16, where you ship it.

**Before you start:** Python and Git from stage 2, "Python APIs" from stage 3, a working retrieval or LLM script from stages 10 to 13.
**Rough effort:** about 2 to 3 weeks part-time (rough).

## FastAPI

**What it is.** FastAPI is a Python web framework for building HTTP APIs. You declare request and response shapes as Python type hints and Pydantic models, and it validates the data and generates interactive API documentation for you.

**Why it matters.** Most AI services in Python are FastAPI services. Typed request validation catches bad input before it reaches an expensive model call, and the async support suits services that spend their time waiting on other APIs.

**Do this.** Install `fastapi` and `uvicorn`, save the code below as `main.py`, and start it with `uvicorn main:app --reload`. Open `/docs` in a browser and call the endpoint from there. Then send `top_k` as a string with `curl` and read the error FastAPI returns.

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Query(BaseModel):
    text: str
    top_k: int = 3

@app.post("/search")
def search(q: Query):
    return {"query": q.text, "top_k": q.top_k, "results": []}
```

Replace the empty `results` list with a call into your stage 13 store once the shape feels right.

**Tick it when** a valid request returns 200, a request with `top_k` set to `"many"` returns status 422, and you did not write any validation code yourself.
**Read:** [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/)

## Flask

**What it is.** Flask is a small, older Python web framework. It gives you routing and request handling and leaves validation, documentation and most structure to you or to extensions.

**Why it matters.** A lot of existing ML services and internal tools run on Flask, so you will read and maintain it. Writing the same endpoint in both frameworks also shows you what FastAPI automates.

**Do this.** Write the `/search` endpoint from the FastAPI section in Flask, including the input checking that FastAPI did for you. Test it without starting a server by using Flask's built-in test client.

```python
from flask import Flask, jsonify, request

app = Flask(__name__)

@app.post("/search")
def search():
    body = request.get_json(silent=True)
    if not body or "text" not in body:
        return jsonify(error="text is required"), 400
    return jsonify(query=body["text"], results=[])

c = app.test_client()
print(c.post("/search", json={"text": "hi"}).get_json())
print(c.post("/search", json={}).status_code)
```

**Tick it when** the script prints the query result and then `400`, and you can name two things FastAPI would have given you for free.
**Read:** [Flask quickstart](https://flask.palletsprojects.com/en/stable/quickstart/)

## REST APIs

**What it is.** REST is a style for web APIs where each thing (a note, a document, a job) has its own URL, and standard HTTP methods act on it: GET reads, POST creates, PUT or PATCH changes, DELETE removes. Status codes tell the caller what happened.

**Why it matters.** Other teams and tools expect predictable behaviour from your API. Correct status codes (201, 404, 422) and stable URLs make errors easy to diagnose and clients easy to write.

**Do this.** Design a small notes API with three routes: create a note, read a note by id, delete a note. Use 201 for creation, 404 for a missing note and 204 for a successful delete with no body. Check each case with the test client so no server is needed.

```python
from flask import Flask, jsonify, request

app = Flask(__name__)
notes = {}

@app.post("/notes")
def create():
    nid = len(notes) + 1
    notes[nid] = request.get_json()["text"]
    return jsonify(id=nid, text=notes[nid]), 201

@app.get("/notes/<int:nid>")
def read(nid):
    if nid not in notes:
        return jsonify(error="not found"), 404
    return jsonify(id=nid, text=notes[nid])

@app.delete("/notes/<int:nid>")
def delete(nid):
    notes.pop(nid, None)
    return "", 204

c = app.test_client()
print(c.post("/notes", json={"text": "hello"}).status_code)
print(c.get("/notes/1").get_json())
print(c.delete("/notes/1").status_code, c.get("/notes/1").status_code)
```

Note that the id scheme here breaks after a delete, because the next id reuses a number. Fix it with a counter and write down why it matters.

**Tick it when** your script prints 201, the note, then 204 and 404, and the id bug is fixed.
**Read:** [MDN, HTTP request methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods), [Fielding's REST dissertation, chapter 5](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm)

## WebSockets

**What it is.** A WebSocket is a long-lived two-way connection between a client and a server, opened with an HTTP request that is then upgraded. Either side can send messages at any time without a new request.

**Why it matters.** Chat interfaces, live transcription and agents that push progress updates need the server to talk first or keep talking. Plain request and response cannot do that.

**Do this.** Add a WebSocket endpoint to your FastAPI app that echoes messages, and write a small client for it. Run the server, run the client, and then stop the client in the middle to see how the server notices the disconnect.

```python
# server (add to main.py)
from fastapi import WebSocket, WebSocketDisconnect

@app.websocket("/ws")
async def ws_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            text = await websocket.receive_text()
            await websocket.send_text(f"echo: {text}")
    except WebSocketDisconnect:
        pass
```

```python
# client (pip install websockets)
import asyncio
import websockets

async def main():
    async with websockets.connect("ws://localhost:8000/ws") as ws:
        await ws.send("hello")
        print(await ws.recv())

asyncio.run(main())
```

**Tick it when** the client prints `echo: hello` and the server exits its loop cleanly when the client disconnects.
**Read:** [FastAPI, WebSockets](https://fastapi.tiangolo.com/advanced/websockets/), [RFC 6455, The WebSocket Protocol](https://www.rfc-editor.org/rfc/rfc6455)

## Authentication

**What it is.** Authentication answers "who is calling?". The simplest form is an API key sent in a header. Larger systems use tokens such as JWTs, issued after a login through a protocol like OAuth 2.0.

**Why it matters.** An unauthenticated model endpoint lets anyone run up your bill or extract your data. Even an internal tool should check who is calling before it spends GPU time.

**Do this.** Protect an endpoint with an API key read from an environment variable. Compare keys with a constant-time function, never with `==`. Call the endpoint with a good key, a wrong key and no key, and record the three status codes.

```python
import os
import secrets
from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import APIKeyHeader

app = FastAPI()
api_key_header = APIKeyHeader(name="X-API-Key")

def check_key(key: str = Depends(api_key_header)):
    if not secrets.compare_digest(key, os.environ["API_KEY"]):
        raise HTTPException(status_code=401, detail="invalid key")

@app.get("/private", dependencies=[Depends(check_key)])
def private():
    return {"ok": True}
```

**Tick it when** only the request with the correct key returns 200, and the key is not written anywhere in your source file.
**Read:** [FastAPI, Security tutorial](https://fastapi.tiangolo.com/tutorial/security/), [RFC 6749, OAuth 2.0](https://www.rfc-editor.org/rfc/rfc6749)

## Background jobs

**What it is.** A background job is work that continues after the HTTP response has been sent, such as embedding a large upload. FastAPI has a built-in `BackgroundTasks` helper for small jobs. Heavier work goes to a separate worker process fed by a queue, with a tool such as Celery.

**Why it matters.** A web request that waits for a ten-minute indexing job will time out. Returning a job id immediately and letting the caller poll gives users a response and keeps your server free.

**Do this.** Build an endpoint that returns 202 with a job id and starts a five-second task, plus a status endpoint. Then restart the server while a job is running and observe what happens to it. Write two sentences on why that makes `BackgroundTasks` unsuitable for important work.

```python
import time
import uuid
from fastapi import BackgroundTasks, FastAPI

app = FastAPI()
jobs: dict[str, str] = {}

def embed_all(job_id: str):
    jobs[job_id] = "running"
    time.sleep(5)
    jobs[job_id] = "done"

@app.post("/index", status_code=202)
def start(tasks: BackgroundTasks):
    job_id = uuid.uuid4().hex
    jobs[job_id] = "queued"
    tasks.add_task(embed_all, job_id)
    return {"job_id": job_id}

@app.get("/jobs/{job_id}")
def status(job_id: str):
    return {"status": jobs.get(job_id, "unknown")}
```

**Tick it when** polling shows `running` then `done`, and you can explain what a queue gives you that this does not.
**Read:** [FastAPI, Background tasks](https://fastapi.tiangolo.com/tutorial/background-tasks/), [Celery documentation](https://docs.celeryq.dev/en/stable/)

## Streaming responses

**What it is.** Streaming sends a response in pieces as it is produced instead of all at once. For LLMs this means tokens appear as they are generated. Server-Sent Events (SSE) is a simple format for this: each message is a line starting with `data:` followed by a blank line.

**Why it matters.** A model that takes ten seconds to finish feels broken, but one that shows words after half a second feels fast. Streaming is the standard way chat products hide generation time.

**Do this.** Write an endpoint that yields a few words with a short delay between them, then read it from a client that prints each piece the moment it arrives. Check in the terminal that the words appear one by one and not all at the end.

```python
# server
import asyncio
from fastapi import FastAPI
from fastapi.responses import StreamingResponse

app = FastAPI()

async def tokens():
    for word in "streaming keeps users from staring at a blank page".split():
        yield f"data: {word}\n\n"
        await asyncio.sleep(0.2)
    yield "data: [DONE]\n\n"

@app.get("/stream")
async def stream():
    return StreamingResponse(tokens(), media_type="text/event-stream")
```

```python
# client
import requests

with requests.get("http://localhost:8000/stream", stream=True) as r:
    for line in r.iter_lines(decode_unicode=True):
        if line.startswith("data: "):
            print(line[6:], flush=True)
```

**Tick it when** the words print one at a time about 0.2 seconds apart.
**Read:** [MDN, Using server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events), [FastAPI, Custom response classes](https://fastapi.tiangolo.com/advanced/custom-response/)

## Stage project

Put your stage 13 retrieval behind a real API (one to two days).

1. Create a FastAPI app with a `POST /search` endpoint that validates a request model and queries your vector store from stage 13. Return ids, scores and text.
2. Protect every route with the API key dependency. Add a `GET /health` route that needs no key.
3. Add `POST /index` that accepts a batch of texts, returns 202 with a job id, and embeds them in the background. Add `GET /jobs/{id}` for status.
4. Add `GET /answer` that streams an LLM answer built from the search results as SSE. If you have no LLM key, stream a canned sentence word by word.
5. Write five tests with `pytest` and FastAPI's `TestClient`: bad input gives 422, missing key gives an error, the right key works, a missing job gives "unknown", and the stream ends with `[DONE]`.

Done when `pytest` passes, you can use the service from `curl` and from a browser tab at `/docs`, and the streaming endpoint shows words arriving one at a time.
