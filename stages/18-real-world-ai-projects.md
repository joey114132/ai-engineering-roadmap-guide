# Stage 18: Real-world AI projects

This stage turns everything before it into portfolio pieces. Each topic is a small but complete project, and each one names the earlier stages you will lean on. Do at least three of them, finish with the capstone, and ship them with the tests, tracking and security checks from stages 14 to 17, because that is what makes a project look like real engineering.

**Before you start:** Stages 8 and 10 to 14 for most projects, plus stages 15 to 17 for the finishing work.
**Rough effort:** about 1 to 2 weeks part-time per project (rough), and 2 to 3 days for the capstone.

## AI chatbot

**What it is.** A chatbot holds a conversation by sending the running message history to an LLM and showing the reply. The model keeps no memory between calls, so your code owns the history, the system prompt and the limits.

**Why it matters.** Every other project here builds on this one. Getting history, streaming and cost control right once saves you redoing them later.

**Do this.** Uses stage 8 (LLM calls, context windows), stage 14 (streaming API), stage 15 (logging) and stage 17 (guardrails). Build it in these steps.

1. Write a command-line chat loop that resends the message history each turn, with a system prompt. Use any LLM provider.
2. Add a history limit so long chats do not overflow the context window. The function below is a start.
3. Wrap the loop in a FastAPI endpoint that streams the reply with SSE, and add a small HTML page that reads it with `EventSource`.
4. Log each turn as a JSON line with latency and sizes, and add the output guard from stage 17.
5. Write ten test conversations, each checked by a testable rule such as "stays under 100 words".

```python
def trim_history(messages, max_chars=4000):
    """Keep the newest messages that fit; the system prompt is sent separately."""
    kept, total = [], 0
    for m in reversed(messages):
        total += len(m["content"])
        if total > max_chars:
            break
        kept.append(m)
    return list(reversed(kept))
```

**Tick it when** the page shows words arriving as they are generated, a long chat still works, and your ten tests run from one command.
**Read:** [Claude API, streaming messages](https://docs.claude.com/en/docs/build-with-claude/streaming), [OpenAI API, text generation guide](https://platform.openai.com/docs/guides/text)

## RAG knowledge assistant

**What it is.** A RAG (retrieval-augmented generation) assistant answers questions from your own documents. It splits them into chunks, stores their embeddings, finds the chunks closest to the question and has the LLM answer from those chunks only, with citations.

**Why it matters.** This is a very common production use of LLMs. It exercises chunking, retrieval quality, evaluation and keeping answers tied to sources.

**Do this.** Uses stages 7 and 10 (embeddings, chunking, retrieval), stage 13 (vector store), stage 14 (API), stage 15 (evaluation gate) and stage 17 (injection from documents). Build it in these steps.

1. Pick 20 to 50 documents you may use freely, such as an open-source tool's docs, and load them as text with a source name.
2. Chunk with overlap, embed, and store each chunk in a stage 13 vector store with its source as metadata.
3. Retrieve the top chunks, mark them as untrusted data in the prompt, and require citations and a "not found" answer when the chunks do not help.
4. Write 30 questions with the expected source chunk. Measure recall at 5 first, then answer quality, and vary chunk size to see the effect.
5. Run the question set as a CI gate and serve the assistant from your stage 14 API.

```python
def chunk(text, size=500, overlap=100):
    step = size - overlap
    return [text[i:i + size] for i in range(0, max(len(text) - overlap, 1), step)]

print([len(p) for p in chunk("x" * 1200)])  # [500, 500, 400]
```

**Tick it when** at least 90 percent of your answers cite a chunk, you can show recall at 5 for two chunk sizes, and a question outside the documents returns "not found".
**Read:** [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401), [Sentence Transformers quickstart](https://www.sbert.net/docs/quickstart.html)

## AI coding assistant

**What it is.** A coding assistant reads a code base, proposes a change and checks it. A simple version is a loop where the model reads files through tools, writes a patch, runs the tests and retries with the failure output.

**Why it matters.** Tool calling gets a sharp feedback signal here, because tests pass or fail. It also forces you to think about safety, since you run code a model wrote.

**Do this.** Uses stage 8 (LLM calls), stage 11 (tool calling, loops), stage 15 (evaluation) and stage 17 (sandboxing and tool limits). Build it in these steps.

1. Make ten small tasks, each a folder with a buggy function and a failing test.
2. Give the model three tools (list, read and write files) limited to a copy of the task folder. Reject any path that leaves it.
3. Add a `run_tests` tool with a timeout and a fixed command, shown below. The model cannot choose the command.
4. Loop until the tests pass or three attempts are used, and log each tool call.
5. Report how many tasks pass on the first try and within three, and read the failures.

```python
import subprocess
import sys

def run_tests(repo_dir, timeout=60):
    p = subprocess.run([sys.executable, "-m", "pytest", "-x", "-q"], cwd=repo_dir,
                       capture_output=True, text=True, timeout=timeout)
    return p.returncode == 0, (p.stdout + p.stderr)[-2000:]
```

**Tick it when** your report shows pass rates for one try and three tries, and a test that tries to make the model write outside the task folder is blocked.
**Read:** [Evaluating Large Language Models Trained on Code](https://arxiv.org/abs/2107.03374), [SWE-bench](https://arxiv.org/abs/2310.06770)

## Recommendation engine

**What it is.** A recommendation engine suggests items a user is likely to want, based on past behaviour. Simple versions rank by popularity or item similarity. Stronger ones learn vectors for users and items so that nearby vectors mean a likely match.

**Why it matters.** Recommenders power feeds, shops and ranking, and they teach honest evaluation. A model that does not beat the popularity baseline is not worth deploying.

**Do this.** Uses stage 3 (NumPy, Pandas), stage 4 (data cleaning), stage 5 (evaluation, train and test splits), stage 13 (storing and filtering item vectors) and stage 14 (API). Build it in these steps.

1. Download a ratings dataset such as MovieLens, build a user by item matrix of "liked" flags, and hold out one liked item per user.
2. Build a popularity baseline and report hit rate at 10 on the held-out items.
3. Build an item-item recommender, then try matrix factorization or the `implicit` library, and report the same metric.
4. Store item vectors in a stage 13 store and query it while excluding items the user has seen.
5. Serve it from an API endpoint that takes a user id, and read a few results for sense.

```python
import numpy as np

# train: users x items matrix of 0/1 likes
norm = np.linalg.norm(train, axis=0) + 1e-9
sim = (train.T @ train) / np.outer(norm, norm)   # item-item cosine similarity
np.fill_diagonal(sim, 0)
scores = train @ sim                              # one score per user and item
scores[train > 0] = -np.inf                       # never recommend seen items
top10 = np.argsort(-scores, axis=1)[:, :10]
```

**Tick it when** you have a table comparing popularity and your model on the same held-out data, and the API never returns an item the user already liked.
**Read:** [GroupLens, MovieLens datasets](https://grouplens.org/datasets/movielens/), [implicit library docs](https://benfred.github.io/implicit/), [Neural Collaborative Filtering](https://arxiv.org/abs/1708.05031)

## AI research agent

**What it is.** A research agent takes a question, searches, reads the pages it finds, takes notes with sources and writes a short report. It decides when it has enough, within a step budget you set.

**Why it matters.** Agents fail in ways chatbots do not: endless loops, invented citations and tools that fetch hostile content. A budget, a trace and a citation check teach you to control them.

**Do this.** Uses stage 8 (LLM calls), stage 11 (agents, tool calling, MCP), stage 14 (API and background jobs), stage 15 (traces) and stage 17 (injection and tool limits). Build it in these steps.

1. Write a search tool using any search API and a fetch tool that returns truncated page text. The fetch tool refuses non-HTTP schemes and private network addresses.
2. Write the loop: the model picks a tool or says it is done, with a hard cap of eight steps. Treat fetched text as untrusted data.
3. After each page, save a note with the URL and a short quote. The report may only cite URLs in the notes.
4. Add a verifier that checks each report sentence against the quotes and flags unsupported ones.
5. Log every step and run five questions whose answers you know. Count correct answers, unsupported claims and average steps.

**Tick it when** the agent stops on its own within the step cap, every citation in the report appears in your notes, and your table lists the five questions with a verdict for each.
**Read:** [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629), [Model Context Protocol introduction](https://modelcontextprotocol.io/docs/getting-started/intro)

## Stage project

Capstone: a cited research assistant that answers from your own documents first and the web second. It combines the RAG knowledge assistant and the AI research agent (two days).

1. Expose your RAG assistant as one tool of the research agent, called `search_private_docs`, next to the web search and fetch tools. The agent should try the private documents first.
2. Make every claim in the final answer carry a source marker that says whether it came from a private chunk or a web page, and keep the verifier step from the research agent.
3. Serve the agent through your stage 14 API with a streamed progress feed and a background job for long questions.
4. Add the stage 15 gate: twenty fixed questions, a score for citation validity and answer correctness, and a CI check that blocks a drop.
5. Add the stage 17 controls: tool allowlist, redaction before logging, an injection test using a document that contains hostile instructions, and a short risk register.

Done when the agent answers a question that needs both a private document and a web page, refuses to follow the hostile document, CI blocks a deliberate quality regression, and the README shows the architecture, the results table and one failure you found and fixed.
