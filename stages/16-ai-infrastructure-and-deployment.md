# Stage 16: AI infrastructure & deployment

A service that works on your laptop is not yet a service anyone can depend on. This stage covers packaging it, running many copies, giving it GPUs, serving models efficiently and training across machines. It takes the API from stage 14 and the pipeline from stage 15 and puts them somewhere other people can reach, which stage 17 then asks you to secure.

**Before you start:** Stage 2 (Linux and command line), stage 12 (vLLM and Ollama basics), stages 14 and 15 (an API with tests and CI).
**Rough effort:** about 4 to 6 weeks part-time (rough).

## Docker

**What it is.** Docker packages an application and everything it needs (Python version, libraries, system packages) into an image. A container is a running instance of that image, isolated from the rest of the machine.

**Why it matters.** "It works on my machine" stops being an excuse. The same image runs on your laptop, in CI and in the cloud, which is why almost every deployment path in this stage starts from one.

**Do this.** Write a Dockerfile for your stage 14 service, build the image, run it with a port mapped, and call `/health` from the host. Then change one line of application code and rebuild, and look at which layers were reused from the cache. Reorder the Dockerfile so the dependency install comes before the code copy if it did not already.

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build with `docker build -t rag-api .` and run with `docker run -p 8000:8000 rag-api`.

**Tick it when** `curl localhost:8000/health` works against the container, and a code-only change rebuilds without reinstalling dependencies.
**Read:** [Docker get started](https://docs.docker.com/get-started/), [Dockerfile best practices](https://docs.docker.com/build/building/best-practices/)

## Kubernetes

**What it is.** Kubernetes is a system that runs containers across a group of machines. You describe the state you want, such as "three copies of this image behind one address", and it keeps reality matching that description by restarting, replacing and spreading containers.

**Why it matters.** Most teams that serve models at scale run on Kubernetes or a managed service built on it. It handles restarts, rolling updates and scaling, and it is how GPUs are shared between services.

**Do this.** Create a local cluster with `kind` or `minikube`, load your image into it, and apply a Deployment and a Service. Delete one pod by hand and watch Kubernetes replace it. Then change the image tag and watch a rolling update.

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: rag-api
spec:
  replicas: 3
  selector:
    matchLabels: {app: rag-api}
  template:
    metadata:
      labels: {app: rag-api}
    spec:
      containers:
        - name: api
          image: rag-api:latest
          imagePullPolicy: IfNotPresent
          ports: [{containerPort: 8000}]
          readinessProbe:
            httpGet: {path: /health, port: 8000}
---
apiVersion: v1
kind: Service
metadata:
  name: rag-api
spec:
  selector: {app: rag-api}
  ports: [{port: 80, targetPort: 8000}]
```

**Tick it when** `kubectl get pods` shows three running pods, and a pod you delete is replaced without any request failing through the Service.
**Read:** [Kubernetes basics tutorial](https://kubernetes.io/docs/tutorials/kubernetes-basics/), [Scheduling GPUs](https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/)

## Cloud computing

**What it is.** Cloud computing means renting machines and managed services by the hour or by the request instead of owning hardware. The main building blocks are virtual machines, object storage, managed databases, container platforms and GPU instances.

**Why it matters.** Few AI teams own their GPUs. Knowing how to rent the right resource, and how to avoid paying for something you forgot to shut down, is part of the job.

**Do this.** Pick one provider and set a budget alert before you create anything. Deploy your container image to that provider's simplest managed container service, call it from your laptop, and write down what you had to configure: image registry, port, environment variables, public or private access. Delete everything you created and confirm in the billing page that nothing is still running.

**Tick it when** your service answered a request from a public address, the budget alert exists, and your account has no running resources left.
**Read:** [AWS documentation](https://docs.aws.amazon.com/), [Azure documentation](https://learn.microsoft.com/en-us/azure/), [Google Cloud documentation](https://cloud.google.com/docs)

## GPU infrastructure

**What it is.** A GPU runs the matrix maths of neural networks much faster than a CPU, but it has its own limited memory. Most deployment problems come from that memory: the model weights, the working memory for each request (the KV cache for LLMs) and, in training, the optimiser state must all fit.

**Why it matters.** Before you rent or schedule a GPU you should be able to estimate whether your model fits. A wrong estimate means either an out-of-memory crash or paying for a larger card than you need.

**Do this.** Write a small calculator for weights, KV cache and training memory. Use it for a model size you care about, then compare its estimate with `nvidia-smi` on any GPU you can reach. The formulas below are standard rules of thumb that ignore overhead, so expect real use to be somewhat higher.

```python
def weights_gb(params_billion, bytes_per_param):
    return params_billion * bytes_per_param

def kv_cache_gb(layers, kv_heads, head_dim, seq_len, batch, bytes_per_value=2):
    # 2 = one key tensor and one value tensor per layer
    return 2 * layers * kv_heads * head_dim * seq_len * batch * bytes_per_value / 1e9

def training_gb(params_billion):
    # about 16 bytes per parameter with Adam in mixed precision, before activations
    return params_billion * 16

print("fp16 weights, 8B:", weights_gb(8, 2), "GB")
print("4-bit weights, 8B:", weights_gb(8, 0.5), "GB")
print("KV cache:", round(kv_cache_gb(32, 8, 128, 8192, 16), 1), "GB")
print("training state, 8B:", training_gb(8), "GB")
```

**Tick it when** you can explain why the KV cache in the example is larger than the weights, and what changes if you halve the batch.
**Read:** [NVIDIA CUDA documentation](https://docs.nvidia.com/cuda/), [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/)

## Model serving

**What it is.** Model serving is running a model behind an endpoint so it handles many requests efficiently. For LLMs, serving engines such as vLLM batch requests together as they arrive and manage the KV cache memory carefully, which raises throughput a lot compared with a plain loop around `generate`.

**Why it matters.** Serving cost is dominated by how well you keep the GPU busy. The serving engine, not your model code, usually decides your throughput, latency and cost per request.

**Do this.** On a machine with a suitable GPU, start vLLM's OpenAI-compatible server with a small model, then call it with a plain HTTP request. Send ten requests at once with a thread pool and compare total time with ten sequential requests. If you have no GPU, read the paper's description of paged attention and write a half-page summary instead.

```python
# shell first: vllm serve <small-model-name>
import requests

r = requests.post(
    "http://localhost:8000/v1/chat/completions",
    json={"model": "<small-model-name>",
          "messages": [{"role": "user", "content": "Say hi in five words."}],
          "max_tokens": 20},
    timeout=60,
)
print(r.json()["choices"][0]["message"]["content"])
```

**Tick it when** your timing shows ten concurrent requests finishing in far less than ten times one request, or your summary explains why paging the KV cache reduces wasted memory.
**Read:** [vLLM on GitHub](https://github.com/vllm-project/vllm), [Efficient Memory Management for LLM Serving with PagedAttention](https://arxiv.org/abs/2309.06180), [NVIDIA Triton Inference Server docs](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/index.html)

## Distributed training

**What it is.** Distributed training spreads one training job over several processes or GPUs. In data parallelism each process holds a full copy of the model, trains on different data, and averages the gradients so all copies stay identical. Larger models need the model itself split or sharded.

**Why it matters.** Models and datasets outgrow a single GPU, and training time drops when you add workers. The same ideas also explain many fine-tuning scripts you will run.

**Do this.** Run PyTorch DistributedDataParallel on your CPU with two processes. The script trains one step on different data per process, then checks that both processes ended up with the same weights.

```python
# run: torchrun --nproc_per_node=2 ddp_demo.py
import torch
import torch.distributed as dist
from torch.nn.parallel import DistributedDataParallel as DDP

dist.init_process_group("gloo")
rank, world = dist.get_rank(), dist.get_world_size()
torch.manual_seed(rank)  # different data per process
model = DDP(torch.nn.Linear(4, 1))
opt = torch.optim.SGD(model.parameters(), lr=0.1)
x, y = torch.randn(8, 4), torch.randn(8, 1)
torch.nn.functional.mse_loss(model(x), y).backward()
opt.step()
w = model.module.weight.detach().clone()
gathered = [torch.zeros_like(w) for _ in range(world)]
dist.all_gather(gathered, w)
if rank == 0:
    print("weights identical:", all(torch.equal(gathered[0], g) for g in gathered))
dist.destroy_process_group()
```

**Tick it when** it prints `weights identical: True`, and you can explain which step made them identical.
**Read:** [PyTorch, Distributed Data Parallel series](https://pytorch.org/tutorials/beginner/ddp_series_intro.html), [ZeRO paper](https://arxiv.org/abs/1910.02054)

## Ray

**What it is.** Ray is a Python framework for running code in parallel on one machine or a cluster. You mark a function as a remote task, call it many times, and Ray schedules the calls on available workers and returns futures you can collect.

**Why it matters.** Ray is a common way to scale batch embedding, evaluation runs, data processing and some training jobs without writing your own cluster code. Its libraries for training and serving build on the same core.

**Do this.** Turn a slow function into a Ray task, run four calls in parallel, and time them against four sequential calls. Then open the Ray dashboard address printed at start-up and find your tasks.

```python
import time
import ray

ray.init()

@ray.remote
def slow_square(x):
    time.sleep(1)
    return x * x

start = time.time()
print(ray.get([slow_square.remote(i) for i in range(4)]))
print(f"{time.time() - start:.1f}s")
```

**Tick it when** four one-second tasks finish in roughly one to two seconds on a machine with at least four cores, and you can explain why `ray.get` is called once on the whole list.
**Read:** [Ray documentation, getting started](https://docs.ray.io/en/latest/ray-core/walkthrough.html)

## AWS / Azure / GCP

**What it is.** These are the three largest cloud providers. Each offers equivalent building blocks under different names: virtual machines, object storage, container platforms, managed Kubernetes, and managed machine learning services.

**Why it matters.** Employers use different clouds, and a skill transfers if you know the underlying pattern rather than one console. Reading all three catalogues also shows you which services are real equivalents and which are not.

**Do this.** Make a table with one row each for: virtual machine, object storage, container service, managed Kubernetes, managed GPU training, and managed model hosting. Fill in the service name at each of the three providers from their official docs. Mark any cell where the equivalence is not exact and write one sentence on why.

**Tick it when** every cell has a named service with a docs page you opened, and you have flagged at least two non-exact matches.
**Read:** [AWS documentation](https://docs.aws.amazon.com/), [Azure documentation](https://learn.microsoft.com/en-us/azure/), [Google Cloud documentation](https://cloud.google.com/docs)

## Stage project

Ship your stage 14 service as a scalable deployment (one to two days).

1. Build the Docker image with a pinned Python version and a non-root user. Run its test suite inside the container.
2. Write Kubernetes manifests with three replicas, a readiness probe, CPU and memory requests and limits, and a Service. Deploy to a local kind or minikube cluster.
3. Add a load test with a script that sends 200 requests with 20 at a time. Record median and 95th percentile latency before and after you change the replica count.
4. Use Ray to run your regression set from stage 15 in parallel across processes, and report the speed-up against a sequential run.
5. Write a one-page note estimating the GPU memory needed to host the LLM you use, using your calculator, and the monthly cost at one provider based on the price page you read that day.

Done when the three-replica deployment survives deleting a pod during the load test, your latency numbers are in a table, and the memory note shows its arithmetic.
