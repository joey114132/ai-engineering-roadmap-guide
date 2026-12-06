# A Model Behind REST

> Wrap a model in a small web API, and learn which status code each mistake earns.

**Type:** Build   **Prerequisites:** A First Model Behind an API   **Time:** ~15 minutes

![Cover illustration for A Model Behind REST](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A restaurant has a menu, a waiter and a kitchen. You never enter the kitchen. You order by name, and the waiter brings the dish or says why not.

A web API is that waiter for a model. A request names what you want and how. The reply either carries the answer or says what you got wrong, so the caller can fix it.

## Key Terms

- **Endpoint**: one address plus a method that a single handler answers, such as creating a prediction.
- **Request**: the message a caller sends, made of a method, a path and sometimes a body.
- **Status code**: a three-digit number in the reply. It says whether the request worked or who must fix it.
- **JSON**: plain text that holds named values, used for most request and reply bodies.
- **Validation**: checking that a body has the right shape before the model runs.

## The Problem

A model in a notebook is useless to a phone app. The app needs one stable address and a clear reply when something is wrong. What should the reply be for each mistake?

## The Concept

Real AI products reach their models through APIs, so the status code is how every client learns what went wrong.

[![Nine requests arriving one by one and getting status codes](../assets/clip.gif)](../assets/clip.mp4)

*Each request gets a status code. Four worked and five told the caller what to fix.*

![One request travels through a router and a handler](../assets/diagram-request.gif)

*The router picks a handler. The handler checks and answers.*

![The order of checks that decides the status code](../assets/diagram-codes.gif)

*Check the path, then the method, then the body.*

![Status codes received by the nine demo requests](../assets/fig-status-counts.gif)

*Four of the nine requests worked.*

<details><summary>The math (optional)</summary>

The toy model scores a text as (positive words - negative words) / words. For "fast and great" that is 2 / 3 = 0.667, so the label is positive. For "slow and broken" it is -2 / 3, so negative.

Status codes group by their first digit: 2xx worked, 4xx means the caller must change the request. The nine demo requests give two 200, two 201, one 400, two 404, one 405 and one 422.

</details>

## Build It

`handle` is a plain function from a method, a path and a body to a status and a reply. No network is needed to test it.

```python
def handle(self, method, path, body=b""):
    parts = path.strip("/").split("/")
    if parts == ["predictions"]:
        return self._only(method, "POST", lambda: self._create(body))
    ...
    return 404, {"error": "no such path"}
```

A body that is not JSON earns 400. Valid JSON with the wrong shape earns 422. `make_server` puts the same `Api` behind a real socket with `http.server`.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/14-ai-backend-and-api-development/01-a-model-behind-rest -q
python3 phases/14-ai-backend-and-api-development/01-a-model-behind-rest/code/main.py
```

## Use It

FastAPI declares an endpoint with a decorator on a function and checks the body from type hints. Flask maps a URL to a function with a route decorator. Both do the routing, parsing and status codes that `handle` does by hand.

Sources: [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/),
[Flask quickstart](https://flask.palletsprojects.com/en/stable/quickstart/),
[MDN HTTP methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods),
[MDN 422 status](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/422).

## Ship It

`outputs/skill-design-a-model-endpoint.md` lists the endpoints, bodies and status codes before any code.

## Exercises

1. Add `DELETE /predictions/1` and decide which codes it can return.
2. Make `text` fail with 422 when it is longer than 200 characters.
3. Request `GET /predictions/` and say what `handle` returns.
