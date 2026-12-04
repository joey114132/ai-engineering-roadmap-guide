# AI Engineering Roadmap: the full guide

A free, self-paced guide that takes you from the maths behind machine learning to shipping AI systems. It has 18 stages and 123 topics. Every topic has a short explanation, one hands-on exercise you can finish in an afternoon, a test for when you really know it, and links to official sources only.

The topic list comes from [Saurabh Dubey's roadmap post](https://x.com/SaurabhDub28465/status/2126860061935026485) (29 November 2026). The explanations, exercises and projects are written for this guide.

## How to use it

1. Open the stage you are on and work through its topics in order. Each one ends with **Tick it when**: only tick it when that is true, not when you have read the page.
2. Finish the **Stage project** at the end of each stage before moving on. The projects are where the topics start working together.
3. Track your progress in [PROGRESS.md](PROGRESS.md). Fork the repo and tick the boxes in your own copy.

You do not need to go strictly in order. Stages 1 to 6 are the foundation. Stages 7 to 12 build on them, stages 13 to 17 are about running AI in production, and stage 18 is a set of projects that use everything.

## The stages

| # | Stage | What you can do after it |
|---|---|---|
| 1 | [Mathematics & foundations](stages/01-mathematics-and-foundations.md) | Read the maths in a model paper without stopping at every line |
| 2 | [Programming fundamentals](stages/02-programming-fundamentals.md) | Write, version and run real programs from a terminal |
| 3 | [Python for AI](stages/03-python-for-ai.md) | Load, explore and plot data and fit a first model |
| 4 | [Data engineering](stages/04-data-engineering.md) | Turn messy raw data into a clean, repeatable dataset |
| 5 | [Machine learning](stages/05-machine-learning.md) | Train classic models and evaluate them honestly |
| 6 | [Deep learning](stages/06-deep-learning.md) | Build and train neural networks on a GPU |
| 7 | [Natural language processing](stages/07-natural-language-processing.md) | Turn text into vectors and search or classify it |
| 8 | [Large language models](stages/08-large-language-models.md) | Prompt, fine-tune and shrink an LLM |
| 9 | [Generative AI](stages/09-generative-ai.md) | Generate text, images and audio and combine them |
| 10 | [RAG systems](stages/10-rag-systems.md) | Answer questions over your own documents and measure the answers |
| 11 | [AI agents](stages/11-ai-agents.md) | Build a model that calls tools and plans its steps |
| 12 | [AI frameworks & libraries](stages/12-ai-frameworks-and-libraries.md) | Pick the right library instead of writing the plumbing |
| 13 | [Vector databases & storage](stages/13-vector-databases-and-storage.md) | Store and search millions of embeddings |
| 14 | [AI backend & API development](stages/14-ai-backend-and-api-development.md) | Put a model behind a secure, streaming API |
| 15 | [MLOps & LLMOps](stages/15-mlops-and-llmops.md) | Track, version and watch models in production |
| 16 | [AI infrastructure & deployment](stages/16-ai-infrastructure-and-deployment.md) | Containerise, scale and serve models on GPUs |
| 17 | [AI security & governance](stages/17-ai-security-and-governance.md) | Defend against prompt injection and handle data safely |
| 18 | [Real-world AI projects](stages/18-real-world-ai-projects.md) | Ship five complete AI products end to end |

## What every topic contains

- **What it is.** The idea in plain words, with terms defined the first time.
- **Why it matters.** Where it shows up in real AI engineering work.
- **Do this.** One exercise, often with a short runnable Python snippet.
- **Tick it when.** A checkable outcome, so you know when to move on.
- **Read.** One or two links to official docs, the original paper or a free textbook.

## Checking the guide

`python3 tools/check.py` checks that every stage file has all its topics and labels. `python3 tools/check.py --links` also checks that every link answers. Some sites refuse automated requests and are reported rather than hidden.

## Licence

Text: [CC BY 4.0](LICENSE). Code snippets inside the guide may be used freely. The topic list is credited to its author above.
