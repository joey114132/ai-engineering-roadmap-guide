# A Research Agent

> Build an agent that searches, reads, takes notes with sources, stops by itself, and writes a report a verifier can check.

**Type:** Build   **Prerequisites:** 18/04 A Recommender   **Time:** ~15 minutes

![Cover illustration for A Research Agent](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A research agent is a student with a library card and a strict teacher. It reads a page and writes down the page address with one quote. The report may only repeat those notes, and each line must name its page. The teacher stops the student after eight steps and checks every sentence against the notes. A sentence with no note behind it is marked as made up.

## Key Terms

- **Agent loop**: a cycle where the model picks a tool, sees the result, and repeats until it is done.
- **Step cap**: a fixed limit on how many tool calls one run may make.
- **Note**: a saved record of a page address and a short quote from that page.
- **Citation check**: a test that every report line names a page and repeats that page's saved quote.
- **Trace**: the logged list of every step the agent took and what came back.

## The Problem

A question needs facts from several pages. How do you let an agent browse without it looping forever, fetching private addresses, or citing pages it never read?

## The Concept

Code owns the limits. The model only chooses the next tool, and every page it reads is untrusted data.

[![One agent run: search, fetch with a note, a refused address, then the report and the verifier](../assets/clip.gif)](../assets/clip.mp4)

*A page hides an order to fetch a private address. The gate refuses it, and the report still cites only the page that was read.*

![Search, fetch, note, report and verifier](../assets/diagram-agent-flow.gif)

*Stops when done or at step 8.*

![A page text steers the model to a private address and the gate refuses](../assets/diagram-injection-refused.gif)

*Fetched text is data, never orders.*

![Report lines that pass or fail the verifier for five questions](../assets/fig-verifier-flags.gif)

*A greedy writer invents a line when it has no source, and the verifier flags it.*

<details><summary>The math (optional)</summary>

The web here is five invented pages, so every number is checkable. Each of the 5 questions runs in 3 steps, one search and two fetches. The honest writer is correct on 5 of 5, including "not found" for the question the pages cannot answer. One fetch is refused: the page text tells the model to fetch `169.254.169.254`.

A model that never finishes is cut at exactly 8 steps. With a greedy writer, 1 of the 5 reports has 1 line that the verifier flags.

</details>

## Build It

The gate refuses non-web schemes and private addresses, and the loop ends at the cap.

```python
def check_url(url):
    p = urlparse(url)
    if p.scheme not in ("http", "https") or not p.hostname:
        raise PermissionError(f"scheme not allowed: {url}")
    try:
        ip = ipaddress.ip_address(p.hostname)
    except ValueError:
        return
    if ip.is_private or ip.is_loopback or ip.is_link_local:
        raise PermissionError(f"private address: {url}")

for _ in range(max_steps):
    action = model(question, history)
    if action[0] == "done":
        break
```

A real gate also resolves names, since a public-looking name can point at a private address.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/18-real-world-ai-projects/05-a-research-agent -q
python3 phases/18-real-world-ai-projects/05-a-research-agent/code/main.py
```

## Use It

A real agent swaps the fake web for a search API and the stand-in model for an LLM. The step cap, the gate, the notes and the verifier stay the same.

Sources: [ReAct paper](https://arxiv.org/abs/2210.03629),
[Model Context Protocol intro](https://modelcontextprotocol.io/docs/getting-started/intro),
[Python ipaddress](https://docs.python.org/3/library/ipaddress.html).

## Ship It

`outputs/skill-research-agent-check.md` reviews an agent for a step cap, a fetch gate, notes with sources and a verifier.

## Exercises

1. Add a page that tells the model to fetch `file:///etc/passwd` and confirm it is refused.
2. Write a sixth question whose answer is on two pages.
3. Make the verifier also flag a quote that is not a substring of the fetched page.
