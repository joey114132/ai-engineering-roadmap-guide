# A First Model Behind an API

> Train a small model, save it, and wrap it in an interface that checks each request before answering.

**Type:** Build   **Prerequisites:** Gradients and Descent, Arrays That Think in Bulk   **Time:** ~20 minutes

![Cover illustration for A First Model Behind an API](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A model on your laptop helps nobody until others can ask it questions. Picture a restaurant counter. A customer hands in an order form, the counter checks that the form is filled in properly, the kitchen cooks, and a dish comes back.

A badly filled form is handed straight back with a note saying what is wrong. It never reaches the kitchen.

## Key Terms

- **Request**: a message a client sends to ask the model for something.
- **Response**: the message sent back, holding the answer or an error.
- **API**: the agreed way programs send requests to a service and get responses back.
- **Validation**: checking that a request has every field, of the right type and range, before using it.
- **Status code**: a number in the response that says how it went, such as 200 for success and 422 for a problem with the input.

## The Problem

You trained a spam model. A mail app wants to send it an email's link count and exclamation marks and get a verdict back. What if the app forgets a field or sends text where a number belongs?

## The Concept

Most models in use live behind an interface, so handling bad input safely matters as much as the model.

[![Three requests passing the checks, two replied to and one stopped](../assets/clip.gif)](../assets/clip.mp4)

*Requests 1 and 2 reach the model and get 200. Request 3 lacks a field and gets 422.*

![One request from start to finish](../assets/diagram-request-path.png)

*Invalid input is replied to at the check and never reaches the model.*

![Train once and serve many times](../assets/diagram-train-once.png)

*The weights are saved after training and loaded once by the server.*

![Training loss and the served probability curve](../assets/fig-train-and-serve.png)

*Training lowers the loss from 0.69 to 0.01. The served probability rises with the link count.*

<details><summary>The math (optional)</summary>

The model computes p = σ(w·x + b), where σ(z) = 1 / (1 + e⁻ᶻ). Its loss is the average of −[y ln p + (1 − y) ln(1 − p)].

With zero weights every p is 0.5, so the start loss is ln 2 = 0.693. The slope for w is the average of (p − y)·x, and the tests check it against a numerical slope.

</details>

## Build It

`train` runs gradient descent, `save` and `load` use JSON, and `handle` is the whole API in one function with no web framework.

```python
def handle(model, body):
    try:
        x = parse(body)
    except ValueError as e:
        return 422, {"error": str(e)}
    p = predict(model, x)
    return 200, {"spam_probability": round(p, 4), "label": "spam" if p >= 0.5 else "ok"}
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/03-python-for-ai/03-a-first-model-behind-an-api -q
python3 phases/03-python-for-ai/03-a-first-model-behind-an-api/code/main.py
```

## Use It

With FastAPI, a route calls `handle` and returns its status. This is shown as code only, and its test skips when FastAPI is missing.

```python
@app.post("/predict")
def route(body: dict):
    status, out = handle(MODEL, body)
    return JSONResponse(out, status_code=status)
```

Sources: [FastAPI first steps](https://fastapi.tiangolo.com/tutorial/first-steps/),
[FastAPI testing](https://fastapi.tiangolo.com/tutorial/testing/).

## Ship It

`outputs/skill-model-api-checklist.md` reviews a model endpoint for input checks, clear errors and safe loading.

## Exercises

1. Send `{"links": 2, "exclaims": 2}` to `handle` and say which side of 0.5 it lands on.
2. Add a limit of 100 for each field and write the test first.
3. Train with `steps=50` and compare the reply for 5 links and 1 exclamation mark with the full model.
