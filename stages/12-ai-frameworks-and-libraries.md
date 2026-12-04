# Stage 12: AI frameworks & libraries

This stage maps the tools you will meet in real AI engineering jobs: orchestration frameworks (LangChain, LangGraph, LlamaIndex), the Hugging Face ecosystem (the Hub and Transformers), and the engines that serve models (vLLM and Ollama). You already built the underlying ideas by hand in stages 07 to 11, so here the goal is to recognize what each library does for you and where it hides detail. Later stages can then assume you can run, serve and wire up models.

**Before you start:** Stages 08 to 11, and a Python environment where you can install packages (a virtual environment is best). Some exercises need a GPU or a local Ollama install.
**Rough effort:** 3 to 4 weeks of part-time study (rough estimate).

## LangChain

**What it is.** LangChain is a Python library of building blocks for LLM applications: a common interface to many model providers, a tool decorator, document loaders and text splitters, and a prebuilt agent that runs the tool loop for you. Its value is that you can swap providers by changing one string. Its cost is an extra layer to read when something breaks.
**Why it matters.** It is widely used, so you will read LangChain code at work even if you prefer to write your own loop.
**Do this.** Define a tool, call it directly to see that it is an ordinary function, then give it to a prebuilt agent. Set `LC_MODEL` to a provider and model string such as the ones in the LangChain docs, and set that provider's API key.

```python
import os
from langchain.agents import create_agent
from langchain.tools import tool

@tool
def word_count(text: str) -> int:
    """Count the words in a text."""
    return len(text.split())

print(word_count.invoke({"text": "one two three"}))          # no model needed
agent = create_agent(model=os.environ["LC_MODEL"], tools=[word_count])
result = agent.invoke({"messages": [{"role": "user", "content": "How many words are in 'a b c d e'?"}]})
print(result["messages"][-1].content)
```

**Tick it when** the direct call prints 3, the agent answers 5, and you can compare this with your own agent loop from stage 11 line by line.
**Read:** [LangChain introduction](https://python.langchain.com/docs/introduction/) and [LangChain agents](https://docs.langchain.com/oss/python/langchain/agents).

## LangGraph

**What it is.** LangGraph models an agent or workflow as a graph over a shared state. Nodes are Python functions that return updates, edges decide what runs next, and a reducer says how updates merge, for example by appending to a list. A checkpointer saves the state after each step, so a run can be paused, resumed or inspected.
**Why it matters.** Persistent state is what you need for long-running tasks and for putting a human approval step into a flow.
**Do this.** Build a two-step graph whose state list grows by appending, compile it with an in-memory checkpointer, and run it twice on the same thread to see the saved state carry over.

```python
import operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

class State(TypedDict):
    notes: Annotated[list[str], operator.add]      # reducer: updates are appended

def a(state: State):
    return {"notes": ["a ran"]}

def b(state: State):
    return {"notes": ["b ran"]}

g = StateGraph(State)
g.add_node("a", a)
g.add_node("b", b)
g.add_edge(START, "a")
g.add_edge("a", "b")
g.add_edge("b", END)
app = g.compile(checkpointer=InMemorySaver())
cfg = {"configurable": {"thread_id": "t1"}}
print(app.invoke({"notes": []}, cfg))
print(app.invoke({"notes": ["again"]}, cfg))
print(app.get_state(cfg).values)
```

**Tick it when** the second run still contains the notes from the first, and a run on a different `thread_id` starts clean.
**Read:** [LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview) and [LangGraph documentation site](https://langchain-ai.github.io/langgraph/).

## LlamaIndex

**What it is.** LlamaIndex is a framework focused on connecting LLMs to your data. It reads files into documents, splits them into nodes, builds an index (most often a vector index), and offers retrievers and query engines on top. It is the batteries-included version of the pipeline you built in stage 10.
**Why it matters.** For document question answering you can get a working baseline in a few lines and then replace the parts that matter, such as the chunker or the reranker.
**Do this.** Index a few documents with a local embedding model and retrieve from them. Using a retriever avoids needing an LLM key. Install `llama-index` and `llama-index-embeddings-huggingface` first.

```python
from llama_index.core import Document, Settings, VectorStoreIndex
from llama_index.embeddings.huggingface import HuggingFaceEmbedding

Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")
texts = ["To reset your password, use the Forgot password link.",
         "The Seoul office opens at nine.",
         "Invoices are sent on the first day of each month."]
index = VectorStoreIndex.from_documents([Document(text=t) for t in texts])
for hit in index.as_retriever(similarity_top_k=2).retrieve("I forgot my login password"):
    print(round(hit.score, 2), hit.get_content())
```

**Tick it when** the password document ranks first, and you can name where in your stage 10 pipeline each LlamaIndex object (reader, node parser, index, retriever) fits.
**Read:** [LlamaIndex documentation](https://docs.llamaindex.ai/en/stable/).

## Hugging Face

**What it is.** Hugging Face is the main hub for sharing models, datasets and demo apps, plus a set of libraries around it. A model repository holds weights, a config, a tokenizer and a model card that records the license and intended use. The `huggingface_hub` library lets you query and download from Python.
**Why it matters.** Choosing a model is mostly reading cards and files, and downloading cleanly (caching, gated models, specific files) saves hours.
**Do this.** Look up a model's metadata, list its files, and download only its config file.

```python
from huggingface_hub import HfApi, hf_hub_download

name = "Qwen/Qwen2.5-0.5B-Instruct"
info = HfApi().model_info(name)
print(info.pipeline_tag, [s.rfilename for s in info.siblings][:8])
path = hf_hub_download(name, "config.json")
print(open(path).read()[:300])
```

**Tick it when** you can say where the file was cached on disk, which file holds the weights, and what the model's license is, read from its card.
**Read:** [Hugging Face Hub documentation](https://huggingface.co/docs/hub/index) and [huggingface_hub library](https://huggingface.co/docs/huggingface_hub/index).

## Transformers

**What it is.** The Transformers library gives a uniform way to load thousands of pretrained models. The `pipeline` function wraps tokenizer, model and post-processing for common tasks. For control you use the pieces yourself: `AutoTokenizer` turns text into ids, `AutoModel` classes run the network, and `generate` handles decoding.
**Why it matters.** Pipelines get you a demo in minutes, and knowing the pieces lets you debug, batch and customize.
**Do this.** Skip `generate`. Run GPT-2 once, read the logits for the last position, and print the five most likely next tokens.

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

tok = AutoTokenizer.from_pretrained("gpt2")
model = AutoModelForCausalLM.from_pretrained("gpt2")
ids = tok("The capital of France is", return_tensors="pt")
with torch.no_grad():
    logits = model(**ids).logits
top = logits[0, -1].softmax(-1).topk(5)
for p, i in zip(top.values.tolist(), top.indices.tolist()):
    print(repr(tok.decode(i)), round(p, 3))
```

**Tick it when** you can explain why `logits[0, -1]` is the right slice, and what `generate` adds on top of this single forward pass.
**Read:** [Transformers documentation](https://huggingface.co/docs/transformers/index) and [Pipelines tutorial](https://huggingface.co/docs/transformers/pipeline_tutorial).

## vLLM

**What it is.** vLLM is an inference engine for serving LLMs on GPUs with high throughput. Its main ideas are PagedAttention, which stores the key-value cache in small blocks to waste less memory, and continuous batching, which adds new requests to a running batch. It can run offline in Python or as an OpenAI-compatible server.
**Why it matters.** Serving many users with a plain `generate` loop wastes the GPU, and a serving engine is what makes a self-hosted model affordable.
**Do this.** Run a batch of prompts offline with a small model on a GPU machine. Then start the server and call it with the OpenAI client.

```python
from vllm import LLM, SamplingParams

llm = LLM(model="facebook/opt-125m")
params = SamplingParams(temperature=0.8, top_p=0.95, max_tokens=64)
outputs = llm.generate(["The capital of France is", "A robot arm has"], params)
for o in outputs:
    print(repr(o.prompt), "->", repr(o.outputs[0].text))
# server, in a shell:  vllm serve facebook/opt-125m
# then call http://localhost:8000/v1 with any OpenAI-compatible client
```

**Tick it when** both prompts get completions from one `generate` call, and you can explain why serving several requests together is cheaper than serving them one at a time.
**Read:** [vLLM on GitHub](https://github.com/vllm-project/vllm) and [Efficient Memory Management for Large Language Model Serving with PagedAttention](https://arxiv.org/abs/2309.06180).

## Ollama

**What it is.** Ollama runs open-weight models locally with one command and exposes a local HTTP API (on port 11434 by default). It downloads quantized model files for you, so models fit on ordinary laptops. It suits development and small private tools, while vLLM suits high-load serving.
**Why it matters.** It is the fastest way to get a private local model behind an API, which makes it handy for tests that must not send data out.
**Do this.** Install Ollama, pull a small model, and call it from Python with streaming. Run `ollama list` to see your models and pass one name as the argument.

```python
import sys
import ollama

model = sys.argv[1]            # a model you have pulled, see `ollama list`
reply = ollama.chat(model=model, messages=[{"role": "user", "content": "Name two uses of a robot arm."}])
print(reply["message"]["content"])
for part in ollama.chat(model=model, stream=True,
                        messages=[{"role": "user", "content": "Say hi in five words."}]):
    print(part["message"]["content"], end="", flush=True)
print()
```

**Tick it when** both the full reply and the streamed reply print, and you have noted the size of the model file and the time to first token.
**Read:** [Ollama](https://ollama.com/) and [ollama-python on GitHub](https://github.com/ollama/ollama-python).

## Stage project

Build a local "ask my docs" service and compare two ways of running the model. One to two days.

1. Pick a small open-weight model from the Hub with `huggingface_hub`, and note its license and files.
2. Index a folder of documents with LlamaIndex (or your own stage 10 code) using a local embedding model.
3. Write a LangGraph graph with three nodes: retrieve, answer with a model served by Ollama, and a check node that routes back to retrieve once if the answer cites no source.
4. Run the same 10 questions against the model through Ollama and through plain Transformers `generate`, and record time to first token and total time for each.

**Done when** one command answers questions with sources, a table compares the two serving paths, and you can say which one you would use for a team demo and which for a high-load service.
