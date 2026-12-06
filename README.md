# AI Engineering in Motion

[![Text and figures: CC BY 4.0](https://img.shields.io/badge/Text%20%26%20figures-CC%20BY%204.0-lightgrey.svg)](LICENSE)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE-CODE)
![Lessons: 56](https://img.shields.io/badge/lessons-56-brightgreen)
![Languages: English and Korean](https://img.shields.io/badge/lang-EN%20%C2%B7%20KO-orange)
[![Read online](https://img.shields.io/badge/read-online-0a7ea4)](https://ai-engineering-from-scratch.robotics-site.workers.dev)
[![GitHub stars](https://img.shields.io/github/stars/joey114132/ai-engineering-roadmap-guide?style=flat)](https://github.com/joey114132/ai-engineering-roadmap-guide/stargazers)

A free course for people who can read a little Python and want to learn how AI systems are built, from the maths behind machine learning to shipping a model. It has 56 short lessons in English and Korean. In each lesson, you implement one idea in Python and watch the code run as an animation.

**[Read it online](https://ai-engineering-from-scratch.robotics-site.workers.dev)**, nothing to install. Progress is saved in your browser. Prefer GitHub? Open the first lesson, [Vectors and Matrices](phases/01-mathematics-and-foundations/01-vectors-and-matrices/docs/en.md).

<p>
<a href="phases/06-deep-learning/01-a-neural-network-from-scratch/assets/clip.mp4"><img src="phases/06-deep-learning/01-a-neural-network-from-scratch/assets/clip.gif" width="60%" alt="A small network learns XOR"></a>
</p>

*A small network learning XOR, drawn by the lesson's own code. Click the clip for the video.*

Star this repo if you found it useful. For how robots work, see the sister course [Robotics Engineering from Scratch](https://github.com/joey114132/robotics-engineering-from-scratch).

The topic list follows [Saurabh Dubey's roadmap post](https://x.com/SaurabhDub28465/status/2126860061935026485). The lessons, code and figures are written for this course.

## Start in three steps

```bash
git clone https://github.com/joey114132/ai-engineering-roadmap-guide.git
cd ai-engineering-roadmap-guide
pip install -r requirements.txt && python3 -m pytest phases -q
```

Then open the first lesson, [Vectors and Matrices](phases/01-mathematics-and-foundations/01-vectors-and-matrices/docs/en.md), and run its `code/main.py`. Every lesson takes about 15 minutes.

## More lesson clips

<p>
<a href="phases/07-natural-language-processing/02-attention/assets/clip.mp4"><img src="phases/07-natural-language-processing/02-attention/assets/clip.gif" width="48%" alt="Attention weights for one query"></a>
<a href="phases/09-generative-ai/02-diffusion-from-noise/assets/clip.mp4"><img src="phases/09-generative-ai/02-diffusion-from-noise/assets/clip.gif" width="48%" alt="Noise pulled back onto the two training values"></a>
</p>

*Left: one query's attention weights. Right: random noise pulled back onto the two training values, -2 and +2. Click a clip for the video.*

## Read in the terminal

![The aie terminal home screen listing the 18 phases and the next lesson](docs/img/cli-home.png)

`python3 scripts/aie.py` opens the course in your terminal (it needs `pip install rich pillow`). `aie read 07-02` opens a lesson with its figures, `aie quiz 07-02` runs its quiz, `aie daily` gives five review questions and `aie map` lists every lesson. Add `--lang ko` for Korean. Here `aie` is short for `python3 scripts/aie.py`; to type it as written, run `alias aie='python3 scripts/aie.py'` in the repository folder. Progress is kept in `~/.local/state/ai-engineering-course/progress.json`.

## What a lesson gives you

Each lesson folder has the same parts.

- `docs/en.md` and `docs/ko.md`: the idea in plain words, key terms, the problem, the concept with a motion clip, then Build It, Use It and Ship It.
- `code/main.py`: the idea built from scratch with numpy and the standard library, in at most 80 lines, plus its tests.
- `assets/`: Excalidraw diagrams with animated arrows, a data figure, and `clip.gif` with its `clip.mp4`. The clip is drawn by `code/clip.py`, which runs `main.py`, so every number on screen comes from the code.
- `quiz.json` and `quiz.ko.json`: six questions, one before the lesson, three during and two after.
- `outputs/`: a one-page skill card to keep.

Use It sections show the real library (scikit-learn, PyTorch, FastAPI, a vector database). Those snippets are not installed or tested here; their tests skip when the library is missing.

## The 56 lessons

| Phase | # | Lesson |
|---|---|---|
| 01 Mathematics & foundations | 01 | [Vectors and Matrices](phases/01-mathematics-and-foundations/01-vectors-and-matrices/docs/en.md) · [한국어](phases/01-mathematics-and-foundations/01-vectors-and-matrices/docs/ko.md) |
| 01 Mathematics & foundations | 02 | [Gradients and Descent](phases/01-mathematics-and-foundations/02-gradients-and-descent/docs/en.md) · [한국어](phases/01-mathematics-and-foundations/02-gradients-and-descent/docs/ko.md) |
| 01 Mathematics & foundations | 03 | [Chance and Counting](phases/01-mathematics-and-foundations/03-chance-and-counting/docs/en.md) · [한국어](phases/01-mathematics-and-foundations/03-chance-and-counting/docs/ko.md) |
| 02 Programming fundamentals | 01 | [Python and Data Structures](phases/02-programming-fundamentals/01-python-and-data-structures/docs/en.md) · [한국어](phases/02-programming-fundamentals/01-python-and-data-structures/docs/ko.md) |
| 02 Programming fundamentals | 02 | [SQL From Scratch](phases/02-programming-fundamentals/02-sql-from-scratch/docs/en.md) · [한국어](phases/02-programming-fundamentals/02-sql-from-scratch/docs/ko.md) |
| 02 Programming fundamentals | 03 | [Git and the Shell](phases/02-programming-fundamentals/03-git-and-the-shell/docs/en.md) · [한국어](phases/02-programming-fundamentals/03-git-and-the-shell/docs/ko.md) |
| 03 Python for AI | 01 | [Arrays That Think in Bulk](phases/03-python-for-ai/01-arrays-that-think-in-bulk/docs/en.md) · [한국어](phases/03-python-for-ai/01-arrays-that-think-in-bulk/docs/ko.md) |
| 03 Python for AI | 02 | [Tables and Plots](phases/03-python-for-ai/02-tables-and-plots/docs/en.md) · [한국어](phases/03-python-for-ai/02-tables-and-plots/docs/ko.md) |
| 03 Python for AI | 03 | [A First Model Behind an API](phases/03-python-for-ai/03-a-first-model-behind-an-api/docs/en.md) · [한국어](phases/03-python-for-ai/03-a-first-model-behind-an-api/docs/ko.md) |
| 04 Data engineering | 01 | [Collect and Clean](phases/04-data-engineering/01-collect-and-clean/docs/en.md) · [한국어](phases/04-data-engineering/01-collect-and-clean/docs/ko.md) |
| 04 Data engineering | 02 | [Preprocessing and Features](phases/04-data-engineering/02-preprocessing-and-features/docs/en.md) · [한국어](phases/04-data-engineering/02-preprocessing-and-features/docs/ko.md) |
| 04 Data engineering | 03 | [Pipelines and Warehouses](phases/04-data-engineering/03-pipelines-and-warehouses/docs/en.md) · [한국어](phases/04-data-engineering/03-pipelines-and-warehouses/docs/ko.md) |
| 05 Machine learning | 01 | [Fit a Line, Draw a Boundary](phases/05-machine-learning/01-fit-a-line-draw-a-boundary/docs/en.md) · [한국어](phases/05-machine-learning/01-fit-a-line-draw-a-boundary/docs/ko.md) |
| 05 Machine learning | 02 | [Finding Groups](phases/05-machine-learning/02-finding-groups/docs/en.md) · [한국어](phases/05-machine-learning/02-finding-groups/docs/ko.md) |
| 05 Machine learning | 03 | [Honest Scores and Tuning](phases/05-machine-learning/03-honest-scores-and-tuning/docs/en.md) · [한국어](phases/05-machine-learning/03-honest-scores-and-tuning/docs/ko.md) |
| 05 Machine learning | 04 | [Learning by Reward](phases/05-machine-learning/04-learning-by-reward/docs/en.md) · [한국어](phases/05-machine-learning/04-learning-by-reward/docs/ko.md) |
| 06 Deep learning | 01 | [A Neural Network from Scratch](phases/06-deep-learning/01-a-neural-network-from-scratch/docs/en.md) · [한국어](phases/06-deep-learning/01-a-neural-network-from-scratch/docs/ko.md) |
| 06 Deep learning | 02 | [Convolutions](phases/06-deep-learning/02-convolutions/docs/en.md) · [한국어](phases/06-deep-learning/02-convolutions/docs/ko.md) |
| 06 Deep learning | 03 | [Memory in Sequences](phases/06-deep-learning/03-memory-in-sequences/docs/en.md) · [한국어](phases/06-deep-learning/03-memory-in-sequences/docs/ko.md) |
| 06 Deep learning | 04 | [Autograd and GPUs](phases/06-deep-learning/04-autograd-and-gpus/docs/en.md) · [한국어](phases/06-deep-learning/04-autograd-and-gpus/docs/ko.md) |
| 07 Natural language processing | 01 | [Tokens and Embeddings](phases/07-natural-language-processing/01-tokens-and-embeddings/docs/en.md) · [한국어](phases/07-natural-language-processing/01-tokens-and-embeddings/docs/ko.md) |
| 07 Natural language processing | 02 | [Attention](phases/07-natural-language-processing/02-attention/docs/en.md) · [한국어](phases/07-natural-language-processing/02-attention/docs/ko.md) |
| 07 Natural language processing | 03 | [Classify, Tag and Search](phases/07-natural-language-processing/03-classify-tag-and-search/docs/en.md) · [한국어](phases/07-natural-language-processing/03-classify-tag-and-search/docs/ko.md) |
| 08 Large language models | 01 | [How a GPT Writes](phases/08-large-language-models/01-how-a-gpt-writes/docs/en.md) · [한국어](phases/08-large-language-models/01-how-a-gpt-writes/docs/ko.md) |
| 08 Large language models | 02 | [Prompts and Context Windows](phases/08-large-language-models/02-prompts-and-context-windows/docs/en.md) · [한국어](phases/08-large-language-models/02-prompts-and-context-windows/docs/ko.md) |
| 08 Large language models | 03 | [Fine-Tune and Shrink](phases/08-large-language-models/03-fine-tune-and-shrink/docs/en.md) · [한국어](phases/08-large-language-models/03-fine-tune-and-shrink/docs/ko.md) |
| 09 Generative AI | 01 | [Sampling the Next Word](phases/09-generative-ai/01-sampling-the-next-word/docs/en.md) · [한국어](phases/09-generative-ai/01-sampling-the-next-word/docs/ko.md) |
| 09 Generative AI | 02 | [Diffusion from Noise](phases/09-generative-ai/02-diffusion-from-noise/docs/en.md) · [한국어](phases/09-generative-ai/02-diffusion-from-noise/docs/ko.md) |
| 09 Generative AI | 03 | [Sound, Video and Mixed Inputs](phases/09-generative-ai/03-sound-video-and-mixed-inputs/docs/en.md) · [한국어](phases/09-generative-ai/03-sound-video-and-mixed-inputs/docs/ko.md) |
| 10 RAG systems | 01 | [Chunk and Embed](phases/10-rag-systems/01-chunk-and-embed/docs/en.md) · [한국어](phases/10-rag-systems/01-chunk-and-embed/docs/ko.md) |
| 10 RAG systems | 02 | [Retrieve and Rerank](phases/10-rag-systems/02-retrieve-and-rerank/docs/en.md) · [한국어](phases/10-rag-systems/02-retrieve-and-rerank/docs/ko.md) |
| 10 RAG systems | 03 | [Is the Answer Right?](phases/10-rag-systems/03-is-the-answer-right/docs/en.md) · [한국어](phases/10-rag-systems/03-is-the-answer-right/docs/ko.md) |
| 11 AI agents | 01 | [The Agent Loop](phases/11-ai-agents/01-the-agent-loop/docs/en.md) · [한국어](phases/11-ai-agents/01-the-agent-loop/docs/ko.md) |
| 11 AI agents | 02 | [Memory and Planning](phases/11-ai-agents/02-memory-and-planning/docs/en.md) · [한국어](phases/11-ai-agents/02-memory-and-planning/docs/ko.md) |
| 11 AI agents | 03 | [Many Agents and MCP](phases/11-ai-agents/03-many-agents-and-mcp/docs/en.md) · [한국어](phases/11-ai-agents/03-many-agents-and-mcp/docs/ko.md) |
| 12 AI frameworks & libraries | 01 | [Chains and Graphs](phases/12-ai-frameworks-and-libraries/01-chains-and-graphs/docs/en.md) · [한국어](phases/12-ai-frameworks-and-libraries/01-chains-and-graphs/docs/ko.md) |
| 12 AI frameworks & libraries | 02 | [Model Hubs and Servers](phases/12-ai-frameworks-and-libraries/02-model-hubs-and-servers/docs/en.md) · [한국어](phases/12-ai-frameworks-and-libraries/02-model-hubs-and-servers/docs/ko.md) |
| 13 Vector databases & storage | 01 | [A Vector Index From Scratch](phases/13-vector-databases-and-storage/01-a-vector-index-from-scratch/docs/en.md) · [한국어](phases/13-vector-databases-and-storage/01-a-vector-index-from-scratch/docs/ko.md) |
| 13 Vector databases & storage | 02 | [Filters, Storage and Choice](phases/13-vector-databases-and-storage/02-filters-storage-and-choice/docs/en.md) · [한국어](phases/13-vector-databases-and-storage/02-filters-storage-and-choice/docs/ko.md) |
| 14 AI backend & API development | 01 | [A Model Behind REST](phases/14-ai-backend-and-api-development/01-a-model-behind-rest/docs/en.md) · [한국어](phases/14-ai-backend-and-api-development/01-a-model-behind-rest/docs/ko.md) |
| 14 AI backend & API development | 02 | [Streaming Tokens](phases/14-ai-backend-and-api-development/02-streaming-tokens/docs/en.md) · [한국어](phases/14-ai-backend-and-api-development/02-streaming-tokens/docs/ko.md) |
| 14 AI backend & API development | 03 | [Keys and Queues](phases/14-ai-backend-and-api-development/03-keys-and-queues/docs/en.md) · [한국어](phases/14-ai-backend-and-api-development/03-keys-and-queues/docs/ko.md) |
| 15 MLOps & LLMOps | 01 | [Track and Version](phases/15-mlops-and-llmops/01-track-and-version/docs/en.md) · [한국어](phases/15-mlops-and-llmops/01-track-and-version/docs/ko.md) |
| 15 MLOps & LLMOps | 02 | [Watch for Drift](phases/15-mlops-and-llmops/02-watch-for-drift/docs/en.md) · [한국어](phases/15-mlops-and-llmops/02-watch-for-drift/docs/ko.md) |
| 15 MLOps & LLMOps | 03 | [Gate Every Release](phases/15-mlops-and-llmops/03-gate-every-release/docs/en.md) · [한국어](phases/15-mlops-and-llmops/03-gate-every-release/docs/ko.md) |
| 16 AI infrastructure & deployment | 01 | [Containers and Serving](phases/16-ai-infrastructure-and-deployment/01-containers-and-serving/docs/en.md) · [한국어](phases/16-ai-infrastructure-and-deployment/01-containers-and-serving/docs/ko.md) |
| 16 AI infrastructure & deployment | 02 | [GPUs and Many Machines](phases/16-ai-infrastructure-and-deployment/02-gpus-and-many-machines/docs/en.md) · [한국어](phases/16-ai-infrastructure-and-deployment/02-gpus-and-many-machines/docs/ko.md) |
| 16 AI infrastructure & deployment | 03 | [Sizing for the Cloud](phases/16-ai-infrastructure-and-deployment/03-sizing-for-the-cloud/docs/en.md) · [한국어](phases/16-ai-infrastructure-and-deployment/03-sizing-for-the-cloud/docs/ko.md) |
| 17 AI security & governance | 01 | [Prompt Injection and Guardrails](phases/17-ai-security-and-governance/01-prompt-injection-and-guardrails/docs/en.md) · [한국어](phases/17-ai-security-and-governance/01-prompt-injection-and-guardrails/docs/ko.md) |
| 17 AI security & governance | 02 | [Privacy and Model Security](phases/17-ai-security-and-governance/02-privacy-and-model-security/docs/en.md) · [한국어](phases/17-ai-security-and-governance/02-privacy-and-model-security/docs/ko.md) |
| 17 AI security & governance | 03 | [Red Teams and Rules](phases/17-ai-security-and-governance/03-red-teams-and-rules/docs/en.md) · [한국어](phases/17-ai-security-and-governance/03-red-teams-and-rules/docs/ko.md) |
| 18 Real-world AI projects | 01 | [A Chatbot](phases/18-real-world-ai-projects/01-a-chatbot/docs/en.md) · [한국어](phases/18-real-world-ai-projects/01-a-chatbot/docs/ko.md) |
| 18 Real-world AI projects | 02 | [A Knowledge Assistant](phases/18-real-world-ai-projects/02-a-knowledge-assistant/docs/en.md) · [한국어](phases/18-real-world-ai-projects/02-a-knowledge-assistant/docs/ko.md) |
| 18 Real-world AI projects | 03 | [A Coding Assistant](phases/18-real-world-ai-projects/03-a-coding-assistant/docs/en.md) · [한국어](phases/18-real-world-ai-projects/03-a-coding-assistant/docs/ko.md) |
| 18 Real-world AI projects | 04 | [A Recommender](phases/18-real-world-ai-projects/04-a-recommender/docs/en.md) · [한국어](phases/18-real-world-ai-projects/04-a-recommender/docs/ko.md) |
| 18 Real-world AI projects | 05 | [A Research Agent](phases/18-real-world-ai-projects/05-a-research-agent/docs/en.md) · [한국어](phases/18-real-world-ai-projects/05-a-research-agent/docs/ko.md) |

## The reference guide

The [stages/](stages/) folder holds the longer reference guide behind the lessons: 18 stages and 123 topics, each with an exercise and official reading. Track it in [PROGRESS.md](PROGRESS.md).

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

### What every topic contains

- **What it is.** The idea in plain words, with terms defined the first time.
- **Why it matters.** Where it shows up in real AI engineering work.
- **Do this.** One exercise, often with a short runnable Python snippet.
- **Tick it when.** A checkable outcome, so you know when to move on.
- **Read.** One or two links to official docs, the original paper or a free textbook.

## Checking the course

- `python3 -m pytest phases -q` runs every lesson's tests.
- `python3 scripts/check_lessons.py` checks every lesson's structure, word limits, images, quiz and clip.
- `python3 -m pytest scripts/tests_aie -q` checks the terminal reader and the glossary.
- `python3 tools/check.py --links` checks the reference guide's topics and links.
- Rebuilding figures needs Node with puppeteer (`scripts/build_figures.py`). Rebuilding clips needs ffmpeg (`scripts/build_clips.py`).

## Licence

Text and figures: [CC BY 4.0](LICENSE). Code: [MIT](LICENSE-CODE). The topic list is credited to its author above.
