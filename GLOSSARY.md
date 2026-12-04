# Glossary

Every term from the lessons' Key Terms, A to Z, with the lesson that introduces it.

| Term | Meaning | Lesson |
|---|---|---|
| **Activation** | a bend, such as tanh, applied to each unit so stacked layers can learn curves. | [06-01](phases/06-deep-learning/01-a-neural-network-from-scratch/docs/en.md) |
| **Agent** | the learner that picks actions. | [05-04](phases/05-machine-learning/04-learning-by-reward/docs/en.md) |
| **Agent loop** | a cycle where the model picks a tool, sees the result, and repeats until it is done. | [18-05](phases/18-real-world-ai-projects/05-a-research-agent/docs/en.md) |
| **AI governance** | the rules, roles and records an organisation uses to approve, monitor and fix its AI systems. | [17-03](phases/17-ai-security-and-governance/03-red-teams-and-rules/docs/en.md) |
| **Alert threshold** | the score above which the monitor raises an alarm. | [15-02](phases/15-mlops-and-llmops/02-watch-for-drift/docs/en.md) |
| **All-reduce** | a step where every GPU ends up with the average of all the gradients. | [16-02](phases/16-ai-infrastructure-and-deployment/02-gpus-and-many-machines/docs/en.md) |
| **Allowlist** | a short list of permitted tool names and argument names. Anything not on it is refused. | [17-01](phases/17-ai-security-and-governance/01-prompt-injection-and-guardrails/docs/en.md) |
| **API** | the agreed way programs send requests to a service and get responses back. | [03-03](phases/03-python-for-ai/03-a-first-model-behind-an-api/docs/en.md) |
| **API key** | a long random secret a caller sends to prove who it is. The server keeps only its hash. | [14-03](phases/14-ai-backend-and-api-development/03-keys-and-queues/docs/en.md) |
| **Array** | a block of numbers of one type with a fixed shape. | [03-01](phases/03-python-for-ai/01-arrays-that-think-in-bulk/docs/en.md) |
| **Attention** | a weighted look at every earlier item, so distant words are one hop away. | [06-03](phases/06-deep-learning/03-memory-in-sequences/docs/en.md) |
| **Autograd** | code that records each operation, then walks the record backward to get every gradient. | [06-04](phases/06-deep-learning/04-autograd-and-gpus/docs/en.md) |
| **Autoscaling** | starting and stopping instances as the load changes. | [16-03](phases/16-ai-infrastructure-and-deployment/03-sizing-for-the-cloud/docs/en.md) |
| **Axis** | the direction an operation runs along, such as down the rows. | [03-01](phases/03-python-for-ai/01-arrays-that-think-in-bulk/docs/en.md) |
| **Background job** | slow work that is saved and done after the reply, so the caller is not kept waiting. | [14-03](phases/14-ai-backend-and-api-development/03-keys-and-queues/docs/en.md) |
| **Backpropagation** | the chain rule run backward, giving every weight its share of the blame. | [06-01](phases/06-deep-learning/01-a-neural-network-from-scratch/docs/en.md) |
| **Base rate** | how common something is before any test, such as the share of mail that is spam. | [01-03](phases/01-mathematics-and-foundations/03-chance-and-counting/docs/en.md) |
| **Baseline** | a dumb guess a real model must beat, such as always saying the average. | [05-01](phases/05-machine-learning/01-fit-a-line-draw-a-boundary/docs/en.md) |
| **Batching** | running several requests through the model in one call. | [16-01](phases/16-ai-infrastructure-and-deployment/01-containers-and-serving/docs/en.md) |
| **Big-O** | how the number of steps grows as the data grows. Constant means it does not. | [02-01](phases/02-programming-fundamentals/01-python-and-data-structures/docs/en.md) |
| **BM25** | a keyword score that rewards rare words found in a passage and trims the bonus for long passages. | [10-02](phases/10-rag-systems/02-retrieve-and-rerank/docs/en.md) |
| **BPE** | byte-pair encoding. It builds tokens by repeatedly gluing the most common neighbouring pair. | [07-01](phases/07-natural-language-processing/01-tokens-and-embeddings/docs/en.md) |
| **Branch** | a movable label that points to one commit. | [02-03](phases/02-programming-fundamentals/03-git-and-the-shell/docs/en.md) |
| **Broadcasting** | stretching a smaller array across a bigger one so they can be combined. | [03-01](phases/03-python-for-ai/01-arrays-that-think-in-bulk/docs/en.md) |
| **Canary** | a secret marker string placed in a prompt. If it shows up in a reply, the prompt leaked. | [17-03](phases/17-ai-security-and-governance/03-red-teams-and-rules/docs/en.md) |
| **Chain** | steps that always run in the same order, each one passing its result to the next. | [12-01](phases/12-ai-frameworks-and-libraries/01-chains-and-graphs/docs/en.md) |
| **Chunk** | a short passage cut from a document, small enough to compare with a question and to fit into a prompt. | [10-01](phases/10-rag-systems/01-chunk-and-embed/docs/en.md) |
| **CI** | a server that runs checks automatically whenever the code or model changes. | [15-03](phases/15-mlops-and-llmops/03-gate-every-release/docs/en.md) |
| **Citation** | a tag that names the document and chunk an answer came from. | [18-02](phases/18-real-world-ai-projects/02-a-knowledge-assistant/docs/en.md) |
| **Citation check** | a test that every report line names a page and repeats that page's saved quote. | [18-05](phases/18-real-world-ai-projects/05-a-research-agent/docs/en.md) |
| **Classification** | predicting a category, such as pass or fail. | [05-01](phases/05-machine-learning/01-fit-a-line-draw-a-boundary/docs/en.md) |
| **Clustering** | sorting items into groups by similarity, with no labels. | [05-02](phases/05-machine-learning/02-finding-groups/docs/en.md) |
| **Column** | all the values of one named field, such as accuracy. | [03-02](phases/03-python-for-ai/02-tables-and-plots/docs/en.md) |
| **Combination** | a way to choose k things out of n when order does not matter. | [01-03](phases/01-mathematics-and-foundations/03-chance-and-counting/docs/en.md) |
| **Commit** | a saved snapshot of your files, plus a pointer to the commit before it. | [02-03](phases/02-programming-fundamentals/03-git-and-the-shell/docs/en.md) |
| **Commit id** | a code naming one exact saved version of those files. It never changes. | [12-02](phases/12-ai-frameworks-and-libraries/02-model-hubs-and-servers/docs/en.md) |
| **Computation graph** | the recorded steps, with a node for each number and arrows from inputs to results. | [06-04](phases/06-deep-learning/04-autograd-and-gpus/docs/en.md) |
| **Conditional probability** | the chance of one thing once you know another happened, such as spam given flagged. | [01-03](phases/01-mathematics-and-foundations/03-chance-and-counting/docs/en.md) |
| **Container** | a packaged program with everything it needs, run in isolation from other programs on the machine. | [16-01](phases/16-ai-infrastructure-and-deployment/01-containers-and-serving/docs/en.md) |
| **Context window** | the most text a model can read and write in one request, prompt and reply together. | [08-02](phases/08-large-language-models/02-prompts-and-context-windows/docs/en.md) |
| **Continuous batching** | the server refills a slot the moment its reply ends, instead of waiting for the whole batch. | [12-02](phases/12-ai-frameworks-and-libraries/02-model-hubs-and-servers/docs/en.md) |
| **Cosine similarity** | how closely two vectors point the same way, from -1 to 1. | [07-01](phases/07-natural-language-processing/01-tokens-and-embeddings/docs/en.md) |
| **Critic** | an agent that checks a draft against written rules and lists every broken rule. | [11-03](phases/11-ai-agents/03-many-agents-and-mcp/docs/en.md) |
| **Cross-validation** | rotating which slice is held out, then averaging the scores. | [05-03](phases/05-machine-learning/03-honest-scores-and-tuning/docs/en.md) |
| **Curvature** | how sharply the loss bends. The steepest bend caps the safe learning rate. | [01-02](phases/01-mathematics-and-foundations/02-gradients-and-descent/docs/en.md) |
| **Data leakage** | test-row information sneaking into training, which makes scores look better than they are. | [04-02](phases/04-data-engineering/02-preprocessing-and-features/docs/en.md) |
| **Data parallelism** | every GPU holds the full model and trains on its own shard. | [16-02](phases/16-ai-infrastructure-and-deployment/02-gpus-and-many-machines/docs/en.md) |
| **Dataclass** | a Python class for a bundle of named fields, with the boilerplate written for you. | [02-01](phases/02-programming-fundamentals/01-python-and-data-structures/docs/en.md) |
| **Denoiser** | a model that guesses which part of a noisy input is noise. | [09-02](phases/09-generative-ai/02-diffusion-from-noise/docs/en.md) |
| **Determinant** | the factor by which a matrix scales areas. Zero means the sheet is flattened. | [01-01](phases/01-mathematics-and-foundations/01-vectors-and-matrices/docs/en.md) |
| **Dict** | a table from keys to values. Finding a key takes about one step, however big it gets. | [02-01](phases/02-programming-fundamentals/01-python-and-data-structures/docs/en.md) |
| **Dimension table** | a small table of names that facts point to, such as users. | [04-03](phases/04-data-engineering/03-pipelines-and-warehouses/docs/en.md) |
| **Discount (gamma)** | how much a reward one step later is worth today. | [05-04](phases/05-machine-learning/04-learning-by-reward/docs/en.md) |
| **Distribution** | how the values of one column are spread out. | [03-02](phases/03-python-for-ai/02-tables-and-plots/docs/en.md) |
| **Drift** | a change in what the model receives compared with what it was trained on. | [15-02](phases/15-mlops-and-llmops/02-watch-for-drift/docs/en.md) |
| **Duplicate** | a row repeated exactly. Keeping every copy makes one fact count twice. | [04-01](phases/04-data-engineering/01-collect-and-clean/docs/en.md) |
| **Edge** | the link that says which node runs next. It can be fixed or chosen from the state. | [12-01](phases/12-ai-frameworks-and-libraries/01-chains-and-graphs/docs/en.md) |
| **Eigenvalue** | how many times longer its eigenvector comes out. A negative one also flips it. | [01-01](phases/01-mathematics-and-foundations/01-vectors-and-matrices/docs/en.md) |
| **Eigenvector** | a direction the matrix only stretches. The arrow comes out on the same line, never turned. | [01-01](phases/01-mathematics-and-foundations/01-vectors-and-matrices/docs/en.md) |
| **ELT** | extract, load, transform. Store the raw data first, then reshape it inside the database with SQL. | [04-03](phases/04-data-engineering/03-pipelines-and-warehouses/docs/en.md) |
| **Embedding** | a short list of numbers standing for a token, placed so similar tokens sit near each other. | [07-01](phases/07-natural-language-processing/01-tokens-and-embeddings/docs/en.md) |
| **Endpoint** | one address plus a method that a single handler answers, such as creating a prediction. | [14-01](phases/14-ai-backend-and-api-development/01-a-model-behind-rest/docs/en.md) |
| **Entity tagging** | giving each word a tag, such as person, place or none. | [07-03](phases/07-natural-language-processing/03-classify-tag-and-search/docs/en.md) |
| **ETL** | extract, transform, load. Reshape the data in code first, then store only the result. | [04-03](phases/04-data-engineering/03-pipelines-and-warehouses/docs/en.md) |
| **Evaluation** | running a prompt on cases with known answers and counting how many it gets right. | [08-02](phases/08-large-language-models/02-prompts-and-context-windows/docs/en.md) |
| **Experiment tracking** | writing down, for every run, the settings, the data used and the scores it got. | [15-01](phases/15-mlops-and-llmops/01-track-and-version/docs/en.md) |
| **Explained variance** | the share of the spread one direction carries. | [05-02](phases/05-machine-learning/02-finding-groups/docs/en.md) |
| **Exploration** | sometimes trying a random action to find something better. | [05-04](phases/05-machine-learning/04-learning-by-reward/docs/en.md) |
| **Fact table** | a table of measured events or totals, such as money spent per day. | [04-03](phases/04-data-engineering/03-pipelines-and-warehouses/docs/en.md) |
| **Faithfulness** | the share of an answer's sentences that the retrieved passages support. It checks grounding, not truth. | [10-03](phases/10-rag-systems/03-is-the-answer-right/docs/en.md) |
| **Fallback** | a safe fixed reply the system uses when a check fails. | [17-01](phases/17-ai-security-and-governance/01-prompt-injection-and-guardrails/docs/en.md) |
| **Feature engineering** | building a new column from old ones, such as a flag for age 45 or older. | [04-02](phases/04-data-engineering/02-preprocessing-and-features/docs/en.md) |
| **Feature map** | the grid of scores the kernel makes, one per window position. | [06-02](phases/06-deep-learning/02-convolutions/docs/en.md) |
| **Fine-tuning** | continuing to train a pretrained model on your own examples so it learns a style or task. | [08-03](phases/08-large-language-models/03-fine-tune-and-shrink/docs/en.md) |
| **First-token wait** | the time until the reader sees the first piece of the answer. | [14-02](phases/14-ai-backend-and-api-development/02-streaming-tokens/docs/en.md) |
| **Forward process** | adding noise by the schedule until almost nothing of the original is left. | [09-02](phases/09-generative-ai/02-diffusion-from-noise/docs/en.md) |
| **Frame** | one message on a WebSocket, with a small header that says its type and length. | [14-02](phases/14-ai-backend-and-api-development/02-streaming-tokens/docs/en.md) |
| **Gate** | a number between 0 and 1 that says how much of something to let through. | [06-03](phases/06-deep-learning/03-memory-in-sequences/docs/en.md) |
| **Gold passage** | the passage a person marked as holding the answer to a test question. | [10-03](phases/10-rag-systems/03-is-the-answer-right/docs/en.md) |
| **Golden set** | a fixed set of labelled examples used to score every model the same way. | [15-03](phases/15-mlops-and-llmops/03-gate-every-release/docs/en.md) |
| **GPU** | a chip with thousands of small lanes, built to do many simple operations together. | [06-04](phases/06-deep-learning/04-autograd-and-gpus/docs/en.md) |
| **Gradient** | the slope of the loss along each setting. It points uphill, so we step the other way. | [01-02](phases/01-mathematics-and-foundations/02-gradients-and-descent/docs/en.md) |
| **Gradient descent** | repeat "measure the slope, step against it" until the loss stops falling. | [01-02](phases/01-mathematics-and-foundations/02-gradients-and-descent/docs/en.md) |
| **Greedy decoding** | always taking the single most likely next token. It is fast but tends to loop. | [09-01](phases/09-generative-ai/01-sampling-the-next-word/docs/en.md) |
| **Group by** | puts rows with the same value into one pile so each pile gets one result. | [02-02](phases/02-programming-fundamentals/02-sql-from-scratch/docs/en.md) |
| **Guardrail** | a check around a model call that screens inputs or outputs and blocks or replaces bad ones. | [17-01](phases/17-ai-security-and-governance/01-prompt-injection-and-guardrails/docs/en.md) |
| **Hash** | a fixed-length fingerprint computed from content. Any change to the content gives a different one. | [02-03](phases/02-programming-fundamentals/03-git-and-the-shell/docs/en.md) |
| **Headroom** | extra capacity kept above the measured load. | [16-03](phases/16-ai-infrastructure-and-deployment/03-sizing-for-the-cloud/docs/en.md) |
| **Heap** | a list arranged so the smallest item is always first. Adding or removing one is fast. | [02-01](phases/02-programming-fundamentals/01-python-and-data-structures/docs/en.md) |
| **Hidden layer** | a middle row of units that reshapes the input before the final guess. | [06-01](phases/06-deep-learning/01-a-neural-network-from-scratch/docs/en.md) |
| **Hidden state** | the running note a recurrent network rewrites after reading each new input. | [06-03](phases/06-deep-learning/03-memory-in-sequences/docs/en.md) |
| **Histogram** | bars that count how many values fall in each equal-width range. | [03-02](phases/03-python-for-ai/02-tables-and-plots/docs/en.md) |
| **Hit rate at k** | the share of users whose hidden item appears in their top k recommended items. | [18-04](phases/18-real-world-ai-projects/04-a-recommender/docs/en.md) |
| **Hold-out** | a liked item hidden from the data on purpose, so it can test the recommender. | [18-04](phases/18-real-world-ai-projects/04-a-recommender/docs/en.md) |
| **Hub** | a website that keeps model files in versioned folders and lets programs download them. | [12-02](phases/12-ai-frameworks-and-libraries/02-model-hubs-and-servers/docs/en.md) |
| **Hyperparameter** | a setting you choose before fitting, such as polynomial degree. | [05-03](phases/05-machine-learning/03-honest-scores-and-tuning/docs/en.md) |
| **Idempotent** | running it twice leaves the same result as running it once. | [04-03](phases/04-data-engineering/03-pipelines-and-warehouses/docs/en.md) |
| **Imputation** | filling a gap with a learned value, such as the median of the training rows. | [04-02](phases/04-data-engineering/02-preprocessing-and-features/docs/en.md) |
| **Index** | a lookup table that finds rows by key without checking each one. | [02-02](phases/02-programming-fundamentals/02-sql-from-scratch/docs/en.md) |
| **Indirect injection** | an injection hidden in a web page, email or document the system retrieves, not typed by the user. | [17-01](phases/17-ai-security-and-governance/01-prompt-injection-and-guardrails/docs/en.md) |
| **Inertia** | the total squared distance from points to their centre. | [05-02](phases/05-machine-learning/02-finding-groups/docs/en.md) |
| **Instance** | one rented virtual machine that serves requests. | [16-03](phases/16-ai-infrastructure-and-deployment/03-sizing-for-the-cloud/docs/en.md) |
| **Inverted list** | one group of nearby points inside an index, named by its centre. | [13-01](phases/13-vector-databases-and-storage/01-a-vector-index-from-scratch/docs/en.md) |
| **Item-item similarity** | a score saying two items are alike because the same users like both. | [18-04](phases/18-real-world-ai-projects/04-a-recommender/docs/en.md) |
| **Join** | connects rows of two tables whose key columns match. | [02-02](phases/02-programming-fundamentals/02-sql-from-scratch/docs/en.md) |
| **JSON** | plain text that holds named values, used for most request and reply bodies. | [14-01](phases/14-ai-backend-and-api-development/01-a-model-behind-rest/docs/en.md) |
| **JSON-RPC** | the message format MCP uses. Each request has a method name and an id, and each reply carries that id. | [11-03](phases/11-ai-agents/03-many-agents-and-mcp/docs/en.md) |
| **k-means** | drop k centres, assign points, move centres, repeat. | [05-02](phases/05-machine-learning/02-finding-groups/docs/en.md) |
| **Kernel** | the small grid of weights that slides over the image. Its numbers are what the model learns. | [06-02](phases/06-deep-learning/02-convolutions/docs/en.md) |
| **Key** | a vector describing what a token offers, matched against queries. | [07-02](phases/07-natural-language-processing/02-attention/docs/en.md) |
| **KV cache** | memory holding what the model already read, so it need not read it again for each new token. | [12-02](phases/12-ai-frameworks-and-libraries/02-model-hubs-and-servers/docs/en.md) |
| **Latency** | the time from sending a request to getting its answer. | [16-01](phases/16-ai-infrastructure-and-deployment/01-containers-and-serving/docs/en.md) |
| **Learning rate** | how far to step per unit of slope. Often written lr. | [01-02](phases/01-mathematics-and-foundations/02-gradients-and-descent/docs/en.md) |
| **Lease** | a time limit during which one worker owns a job. If the limit passes, the job is free again. | [14-03](phases/14-ai-backend-and-api-development/03-keys-and-queues/docs/en.md) |
| **List** | items stored in order. Finding one means checking them one by one. | [02-01](phases/02-programming-fundamentals/01-python-and-data-structures/docs/en.md) |
| **Logit** | the raw score a model gives each possible next token. Higher means likelier. | [08-01](phases/08-large-language-models/01-how-a-gpt-writes/docs/en.md) |
| **Long-term memory** | facts saved outside the conversation, which the agent searches when a question needs them. | [11-02](phases/11-ai-agents/02-memory-and-planning/docs/en.md) |
| **LoRA** | fine-tuning that freezes the model and trains two small matrices whose product is added to a big one. | [08-03](phases/08-large-language-models/03-fine-tune-and-shrink/docs/en.md) |
| **Loss** | one number that says how wrong a model is. Training tries to make it small. | [01-02](phases/01-mathematics-and-foundations/02-gradients-and-descent/docs/en.md) |
| **LSTM** | a recurrent cell with forget, input and output gates around a memory cell. | [06-03](phases/06-deep-learning/03-memory-in-sequences/docs/en.md) |
| **Matrix** | a grid of numbers that turns every input vector into an output vector by one fixed rule. | [01-01](phases/01-mathematics-and-foundations/01-vectors-and-matrices/docs/en.md) |
| **Matrix factorization** | splitting the likes matrix into small hidden factors for users and items, then rebuilding scores from them. | [18-04](phases/18-real-world-ai-projects/04-a-recommender/docs/en.md) |
| **MCP** | Model Context Protocol, a standard way for an agent to list and call tools on a server. | [11-03](phases/11-ai-agents/03-many-agents-and-mcp/docs/en.md) |
| **Message history** | the list of earlier messages your app sends to the model with each new question. | [18-01](phases/18-real-world-ai-projects/01-a-chatbot/docs/en.md) |
| **Metadata filter** | a rule on an item's labels, such as size or date, that every result must pass. | [13-02](phases/13-vector-databases-and-storage/02-filters-storage-and-choice/docs/en.md) |
| **Missing value** | a cell with no usable answer. Keep it empty, never turn it into 0. | [04-01](phases/04-data-engineering/01-collect-and-clean/docs/en.md) |
| **Model registry** | a list that gives each saved model a name and numbered versions. | [15-01](phases/15-mlops-and-llmops/01-track-and-version/docs/en.md) |
| **MRR** | mean reciprocal rank. Each question scores one divided by the rank of its gold passage, and the scores are averaged. | [10-03](phases/10-rag-systems/03-is-the-answer-right/docs/en.md) |
| **Multi-agent system** | several agents, each with its own job, that pass work to one another. | [11-03](phases/11-ai-agents/03-many-agents-and-mcp/docs/en.md) |
| **Multimodal model** | one model that reads several kinds of input, such as text, sound and images, as one row of tokens. | [09-03](phases/09-generative-ai/03-sound-video-and-mixed-inputs/docs/en.md) |
| **Nearest neighbour** | one of the stored points closest to the query point. | [13-01](phases/13-vector-databases-and-storage/01-a-vector-index-from-scratch/docs/en.md) |
| **Node** | one step in a graph. It reads the state and returns an updated copy. | [12-01](phases/12-ai-frameworks-and-libraries/01-chains-and-graphs/docs/en.md) |
| **Noise schedule** | the list of how much random noise is added at each step. | [09-02](phases/09-generative-ai/02-diffusion-from-noise/docs/en.md) |
| **Normalise** | give one thing one spelling, so stray spaces and capital letters in a city name become one name. | [04-01](phases/04-data-engineering/01-collect-and-clean/docs/en.md) |
| **Note** | a saved record of a page address and a short quote from that page. | [18-05](phases/18-real-world-ai-projects/05-a-research-agent/docs/en.md) |
| **NULL** | a missing value. It is not zero, and comparisons with it are never true. | [02-02](phases/02-programming-fundamentals/02-sql-from-scratch/docs/en.md) |
| **On demand** | paying by the hour, only while an instance runs. | [16-03](phases/16-ai-infrastructure-and-deployment/03-sizing-for-the-cloud/docs/en.md) |
| **One-hot encoding** | turning a category into one yes-or-no column per category. | [04-02](phases/04-data-engineering/02-preprocessing-and-features/docs/en.md) |
| **Open weights** | a model whose trained numbers you can download and run yourself. Its license says how you may use it. | [08-03](phases/08-large-language-models/03-fine-tune-and-shrink/docs/en.md) |
| **Outcome** | one way a trial can end, such as one roll of two dice. | [01-03](phases/01-mathematics-and-foundations/03-chance-and-counting/docs/en.md) |
| **Overfitting** | fitting the training rows so tightly that new rows do worse. | [05-03](phases/05-machine-learning/03-honest-scores-and-tuning/docs/en.md) |
| **Overlap** | the text that two neighbouring fixed-size chunks share, so a sentence near a cut may survive whole in one of them. | [10-01](phases/10-rag-systems/01-chunk-and-embed/docs/en.md) |
| **Padding** | extra border pixels added so the window can also centre on the edge. | [06-02](phases/06-deep-learning/02-convolutions/docs/en.md) |
| **Parameter** | one learned number inside the model. Counting them tells you its memory size. | [08-01](phases/08-large-language-models/01-how-a-gpt-writes/docs/en.md) |
| **pass@k** | the share of tasks solved within k attempts. | [18-03](phases/18-real-world-ai-projects/03-a-coding-assistant/docs/en.md) |
| **Patch** | a small square tile cut from an image, flattened into one row of numbers. | [09-03](phases/09-generative-ai/03-sound-video-and-mixed-inputs/docs/en.md) |
| **PCA** | finding the directions in which the data spreads most. | [05-02](phases/05-machine-learning/02-finding-groups/docs/en.md) |
| **Personal data** | information that can identify a person, such as a name, an email or a phone number. | [17-02](phases/17-ai-security-and-governance/02-privacy-and-model-security/docs/en.md) |
| **Pickle** | Python's file format for saving objects. Loading one can run code stored inside it. | [17-02](phases/17-ai-security-and-governance/02-privacy-and-model-security/docs/en.md) |
| **Pinned fact** | a fact the app stores itself and adds to the system prompt on every call. | [18-01](phases/18-real-world-ai-projects/01-a-chatbot/docs/en.md) |
| **Pipe** | a link that sends one command's output to the next command as its input. | [02-03](phases/02-programming-fundamentals/03-git-and-the-shell/docs/en.md) |
| **Plan** | a list of steps, where some steps need others to finish first. | [11-02](phases/11-ai-agents/02-memory-and-planning/docs/en.md) |
| **Pooling** | shrinking a map by keeping only the strongest score in each small block. | [06-02](phases/06-deep-learning/02-convolutions/docs/en.md) |
| **Popularity baseline** | a recommender that shows every user the items with the most likes overall. | [18-04](phases/18-real-world-ai-projects/04-a-recommender/docs/en.md) |
| **Post-filter** | search first, then drop the results that fail the rule. | [13-02](phases/13-vector-databases-and-storage/02-filters-storage-and-choice/docs/en.md) |
| **Pre-filter** | apply the rule first, then search only the items that pass it. | [13-02](phases/13-vector-databases-and-storage/02-filters-storage-and-choice/docs/en.md) |
| **Probability** | how likely something is, from 0 (never) to 1 (always). | [01-03](phases/01-mathematics-and-foundations/03-chance-and-counting/docs/en.md) |
| **Probe count** | how many lists a search opens. More lists find more neighbours but cost more work. | [13-01](phases/13-vector-databases-and-storage/01-a-vector-index-from-scratch/docs/en.md) |
| **Prompt** | the text you give a model, with instructions, examples and the question. | [08-02](phases/08-large-language-models/02-prompts-and-context-windows/docs/en.md) |
| **Prompt injection** | text that carries instructions meant to change what a model does. | [17-01](phases/17-ai-security-and-governance/01-prompt-injection-and-guardrails/docs/en.md) |
| **PSI** | a score for how far one distribution moved from another. Zero means identical, and bigger means further apart. | [15-02](phases/15-mlops-and-llmops/02-watch-for-drift/docs/en.md) |
| **Q-value** | the expected total future reward of taking an action in a state. | [05-04](phases/05-machine-learning/04-learning-by-reward/docs/en.md) |
| **Quantization** | storing each weight with fewer bits. It saves memory but adds rounding error. | [08-03](phases/08-large-language-models/03-fine-tune-and-shrink/docs/en.md) |
| **Query** | a vector describing what one token is looking for. | [07-02](phases/07-natural-language-processing/02-attention/docs/en.md) |
| **Rank fusion** | merging ranked lists. Each document earns one over (sixty plus its rank) from every list it appears in. | [10-02](phases/10-rag-systems/02-retrieve-and-rerank/docs/en.md) |
| **Readiness check** | a test that keeps traffic away from a copy until its model has loaded. | [16-01](phases/16-ai-infrastructure-and-deployment/01-containers-and-serving/docs/en.md) |
| **Recall** | of all true class 1 rows, the share the model finds. | [05-01](phases/05-machine-learning/01-fit-a-line-draw-a-boundary/docs/en.md) |
| **Recall at k** | the share of questions whose answer text appears in the top k chunks. | [18-02](phases/18-real-world-ai-projects/02-a-knowledge-assistant/docs/en.md) |
| **Recall@k** | the share of test questions whose gold passage appears among the top k results. | [10-03](phases/10-rag-systems/03-is-the-answer-right/docs/en.md) |
| **Red teaming** | attacking your own system on purpose to find failures before others do. | [17-03](phases/17-ai-security-and-governance/03-red-teams-and-rules/docs/en.md) |
| **Redaction** | replacing personal data in text with a label before the text is logged or sent on. | [17-02](phases/17-ai-security-and-governance/02-privacy-and-model-security/docs/en.md) |
| **Reference data** | a sample from training time that live requests are compared against. | [15-02](phases/15-mlops-and-llmops/02-watch-for-drift/docs/en.md) |
| **Regression** | predicting a number, such as a score. | [05-01](phases/05-machine-learning/01-fit-a-line-draw-a-boundary/docs/en.md) |
| **Release gate** | a check that blocks a release when a candidate scores worse than the baseline. | [15-03](phases/15-mlops-and-llmops/03-gate-every-release/docs/en.md) |
| **Replica** | one running copy of a service, started from the same container image. | [16-01](phases/16-ai-infrastructure-and-deployment/01-containers-and-serving/docs/en.md) |
| **Reproducible** | giving the same result when you rerun it with the same settings and data. | [15-01](phases/15-mlops-and-llmops/01-track-and-version/docs/en.md) |
| **Request** | a message a client sends to ask the model for something. | [03-03](phases/03-python-for-ai/03-a-first-model-behind-an-api/docs/en.md) |
| **Reranker** | a second model that reads the question and one passage together and scores the pair. It runs on the top few results only. | [10-02](phases/10-rag-systems/02-retrieve-and-rerank/docs/en.md) |
| **Reserved** | a lower hourly price in return for paying for every hour of the day. | [16-03](phases/16-ai-infrastructure-and-deployment/03-sizing-for-the-cloud/docs/en.md) |
| **Response** | the message sent back, holding the answer or an error. | [03-03](phases/03-python-for-ai/03-a-first-model-behind-an-api/docs/en.md) |
| **Retrieval** | picking the chunks whose embeddings lie nearest the question's embedding. | [18-02](phases/18-real-world-ai-projects/02-a-knowledge-assistant/docs/en.md) |
| **Retry** | running a failed step again before giving up. | [11-02](phases/11-ai-agents/02-memory-and-planning/docs/en.md) |
| **Reverse process** | starting from pure noise and removing a little of it at every step with the denoiser, which creates a new sample. | [09-02](phases/09-generative-ai/02-diffusion-from-noise/docs/en.md) |
| **Reward** | a number the world gives after an action. | [05-04](phases/05-machine-learning/04-learning-by-reward/docs/en.md) |
| **Risk register** | a table of risks, each with a control, an owner and a review date. | [17-03](phases/17-ai-security-and-governance/03-red-teams-and-rules/docs/en.md) |
| **RNN** | a network that reuses the same step on every item of a sequence, carrying the hidden state along. | [06-03](phases/06-deep-learning/03-memory-in-sequences/docs/en.md) |
| **robots.txt** | a file where a site says which paths automated visitors may fetch. A polite collector reads it first. | [04-01](phases/04-data-engineering/01-collect-and-clean/docs/en.md) |
| **Round cap** | a hard limit on how many times the writer and critic may go back and forth. | [11-03](phases/11-ai-agents/03-many-agents-and-mcp/docs/en.md) |
| **Run** | one training attempt with one set of settings. | [15-01](phases/15-mlops-and-llmops/01-track-and-version/docs/en.md) |
| **Safe loader** | a loader that refuses every code reference in the file, so only plain data comes through. | [17-02](phases/17-ai-security-and-governance/02-privacy-and-model-security/docs/en.md) |
| **Sandbox** | a folder copy the model may touch, with every other path refused. | [18-03](phases/18-real-world-ai-projects/03-a-coding-assistant/docs/en.md) |
| **Schema** | a typed description of a tool's name and arguments, shown to the model so it asks correctly. | [11-01](phases/11-ai-agents/01-the-agent-loop/docs/en.md) |
| **Selectivity** | the share of items that pass a filter. A small share means a strict filter. | [13-02](phases/13-vector-databases-and-storage/02-filters-storage-and-choice/docs/en.md) |
| **Semantic search** | finding documents by meaning, not shared words, usually through embeddings. | [07-03](phases/07-natural-language-processing/03-classify-tag-and-search/docs/en.md) |
| **Server-Sent Events** | a one-way stream of text events from a server to a browser over an ordinary web request. | [14-02](phases/14-ai-backend-and-api-development/02-streaming-tokens/docs/en.md) |
| **Shape** | how many rows, columns and so on a grid of numbers has, written as a tuple such as (6, 2). | [03-01](phases/03-python-for-ai/01-arrays-that-think-in-bulk/docs/en.md) |
| **Shard** | the slice of a batch that one GPU works on. | [16-02](phases/16-ai-infrastructure-and-deployment/02-gpus-and-many-machines/docs/en.md) |
| **Shell** | the program where you type commands, such as bash. | [02-03](phases/02-programming-fundamentals/03-git-and-the-shell/docs/en.md) |
| **Short-term memory** | the recent messages that fit inside the model's window. Older ones fall out. | [11-02](phases/11-ai-agents/02-memory-and-planning/docs/en.md) |
| **Slice** | a group of examples that share a trait, such as rare inputs, scored on its own. | [15-03](phases/15-mlops-and-llmops/03-gate-every-release/docs/en.md) |
| **Slot** | one place in the running batch where the model writes one reply. | [12-02](phases/12-ai-frameworks-and-libraries/02-model-hubs-and-servers/docs/en.md) |
| **Span** | one timed step of a request, such as "predict", saved with its duration. | [15-02](phases/15-mlops-and-llmops/02-watch-for-drift/docs/en.md) |
| **Spectrogram** | a picture of how strong each pitch is in each short slice of a sound. | [09-03](phases/09-generative-ai/03-sound-video-and-mixed-inputs/docs/en.md) |
| **Speedup** | how many times faster a step is than on one GPU. | [16-02](phases/16-ai-infrastructure-and-deployment/02-gpus-and-many-machines/docs/en.md) |
| **Standardisation** | shifting a column to mean zero and spread one, so columns share one scale. | [04-02](phases/04-data-engineering/02-preprocessing-and-features/docs/en.md) |
| **Standardize** | rescale each column to average zero and equal spread, so no column dominates. | [03-01](phases/03-python-for-ai/01-arrays-that-think-in-bulk/docs/en.md) |
| **State** | the shared notes of one run, such as the question, the answer so far and what is still missing. | [12-01](phases/12-ai-frameworks-and-libraries/01-chains-and-graphs/docs/en.md) |
| **Status code** | a number in the response that says how it went, such as 200 for success and 422 for a problem with the input. | [03-03](phases/03-python-for-ai/03-a-first-model-behind-an-api/docs/en.md) |
| **Step cap** | a fixed limit on how many tool calls one run may make. | [18-05](phases/18-real-world-ai-projects/05-a-research-agent/docs/en.md) |
| **Step limit** | a hard cap on how many times the loop may run before the program stops it. | [11-01](phases/11-ai-agents/01-the-agent-loop/docs/en.md) |
| **Streaming** | sending a reply to the screen word by word as it is generated. | [18-01](phases/18-real-world-ai-projects/01-a-chatbot/docs/en.md) |
| **Stride** | how many pixels the window moves between scores. | [06-02](phases/06-deep-learning/02-convolutions/docs/en.md) |
| **Supply chain** | everything you download and trust, such as model files and datasets, before your own code runs. | [17-02](phases/17-ai-security-and-governance/02-privacy-and-model-security/docs/en.md) |
| **System prompt** | standing instructions sent with every call, separate from the earlier messages. | [18-01](phases/18-real-world-ai-projects/01-a-chatbot/docs/en.md) |
| **Table** | rows and columns of data, where each row is one record. | [02-02](phases/02-programming-fundamentals/02-sql-from-scratch/docs/en.md) |
| **Temperature** | a dial that flattens the next-token probabilities when high and sharpens them when low. | [08-01](phases/08-large-language-models/01-how-a-gpt-writes/docs/en.md) |
| **Tensor** | an n-dimensional array of numbers that frameworks move between devices. | [06-04](phases/06-deep-learning/04-autograd-and-gpus/docs/en.md) |
| **Test command** | the one fixed command that checks the code, chosen by the app. | [18-03](phases/18-real-world-ai-projects/03-a-coding-assistant/docs/en.md) |
| **Test set** | rows sealed until one final score. | [05-03](phases/05-machine-learning/03-honest-scores-and-tuning/docs/en.md) |
| **TF-IDF** | a word weight that is high for a word frequent in one document but rare across all documents. | [07-03](phases/07-natural-language-processing/03-classify-tag-and-search/docs/en.md) |
| **Timeout** | a time limit after which a running command is stopped. | [18-03](phases/18-real-world-ai-projects/03-a-coding-assistant/docs/en.md) |
| **Token** | one piece of text the model sees, such as a word, a word part or a single character. | [07-01](phases/07-natural-language-processing/01-tokens-and-embeddings/docs/en.md) |
| **Tool** | a function the agent may call, such as a weather lookup. The model asks for it by name and arguments. | [11-01](phases/11-ai-agents/01-the-agent-loop/docs/en.md) |
| **Top-k** | keep only the k likeliest tokens, then draw among them. | [09-01](phases/09-generative-ai/01-sampling-the-next-word/docs/en.md) |
| **Top-p** | keep the fewest likeliest tokens whose probabilities add up to p, then draw among them. | [09-01](phases/09-generative-ai/01-sampling-the-next-word/docs/en.md) |
| **Trace** | the logged list of every step the agent took and what came back. | [18-05](phases/18-real-world-ai-projects/05-a-research-agent/docs/en.md) |
| **Transformer** | a stack of blocks, each with attention and a small feed-forward layer. | [07-02](phases/07-natural-language-processing/02-attention/docs/en.md) |
| **Trimming** | dropping the oldest messages so a chat fits the window while keeping the system message. | [08-02](phases/08-large-language-models/02-prompts-and-context-windows/docs/en.md) |
| **Validation** | checking that a request has every field, of the right type and range, before using it. | [03-03](phases/03-python-for-ai/03-a-first-model-behind-an-api/docs/en.md) |
| **Validation set** | rows used to compare settings, never to fit. | [05-03](phases/05-machine-learning/03-honest-scores-and-tuning/docs/en.md) |
| **Value** | the content a token hands over when it is chosen. | [07-02](phases/07-natural-language-processing/02-attention/docs/en.md) |
| **Vector** | a list of numbers, such as a point's position or the numbers an AI model uses for a word. | [01-01](phases/01-mathematics-and-foundations/01-vectors-and-matrices/docs/en.md) |
| **Vector search** | finding the stored vectors closest to a query vector. Exact search scores every one; approximate indexes skip most of them. | [10-02](phases/10-rag-systems/02-retrieve-and-rerank/docs/en.md) |
| **Vocabulary** | the full list of tokens a model knows, each with its own number. | [07-01](phases/07-natural-language-processing/01-tokens-and-embeddings/docs/en.md) |
| **WebSocket** | a connection that stays open so both sides can send messages at any moment. | [14-02](phases/14-ai-backend-and-api-development/02-streaming-tokens/docs/en.md) |
| **Worst-group gap** | the accuracy of the best group minus the accuracy of the worst group. | [17-03](phases/17-ai-security-and-governance/03-red-teams-and-rules/docs/en.md) |
