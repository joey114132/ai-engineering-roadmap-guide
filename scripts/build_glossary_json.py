# 레슨 Key Terms에서 핵심 용어만 골라 scripts/glossary.json(툴팁용 사전)을 만든다. 정의는 레슨 문장 그대로다.
import json
from pathlib import Path

from lesson_sections import key_terms

ROOT = Path(__file__).resolve().parents[1]
# (Key Terms의 영어 이름, 추가 영어 표기, 추가 한국어 표기). 한국어 표기는 ko 레슨에 실제로 나오는 것만 둔다.
CORE = [
    ("Activation", ["Activations"], []), ("Backpropagation", ["backprop"], ["역전파"]), ("Gradient", ["Gradients"], ["기울기"]),
    ("Gradient descent", [], ["경사 하강"]), ("Learning rate", [], ["학습률"]), ("Loss", [], []), ("Hidden layer", ["Hidden layers"], []),
    ("Tensor", ["Tensors"], ["텐서"]), ("Autograd", [], []), ("Computation graph", [], []), ("Broadcasting", [], []),
    ("Eigenvector", ["Eigenvectors"], []), ("Eigenvalue", ["Eigenvalues"], []), ("Cosine similarity", [], []),
    ("Overfitting", [], []), ("Cross-validation", [], []), ("Hyperparameter", ["Hyperparameters"], []), ("Validation set", [], []),
    ("Test set", [], []), ("Data leakage", [], []), ("Classification", [], ["분류"]), ("Regression", [], []), ("Clustering", [], ["군집"]),
    ("k-means", [], []), ("PCA", [], []), ("Embedding", ["Embeddings"], ["임베딩"]), ("Token", ["Tokens"], ["토큰"]), ("BPE", [], []),
    ("Vocabulary", [], []), ("Attention", [], ["어텐션"]), ("Transformer", ["Transformers"], []), ("Context window", ["Context windows"], []),
    ("Prompt", ["Prompts"], ["프롬프트"]), ("Temperature", [], []), ("Logit", ["Logits"], []), ("Top-k", [], []), ("Top-p", [], []),
    ("Greedy decoding", [], []), ("Fine-tuning", ["Fine-tune"], ["미세 조정"]), ("LoRA", [], []), ("Quantization", [], []),
    ("Open weights", [], []), ("Denoiser", [], []), ("Noise schedule", [], []), ("Multimodal model", [], []), ("Spectrogram", [], []),
    ("Chunk", ["Chunks"], ["청크"]), ("BM25", [], []), ("Vector search", [], []), ("Reranker", [], []), ("Rank fusion", [], []),
    ("Faithfulness", [], []), ("Agent", ["Agents"], ["에이전트"]), ("Agent loop", [], []), ("Tool", ["Tools"], []), ("MCP", [], []),
    ("Multi-agent system", [], []), ("Short-term memory", [], []), ("Long-term memory", [], []), ("KV cache", [], []),
    ("Continuous batching", [], []), ("Latency", [], []), ("Autoscaling", [], []), ("Data parallelism", [], []), ("All-reduce", [], []),
    ("Shard", ["Shards"], []), ("Prompt injection", [], []), ("Guardrail", ["Guardrails"], []), ("Red teaming", [], []),
    ("Drift", [], ["드리프트"]), ("PSI", [], []), ("Experiment tracking", [], []), ("Model registry", [], []), ("Golden set", [], []),
    ("Release gate", [], []), ("Canary", [], []), ("ETL", [], []), ("Idempotent", [], []), ("API", ["APIs"], []), ("Endpoint", ["Endpoints"], []),
]


def sentence(text):
    return text[0].upper() + text[1:]


def build():
    found = {}
    for doc in sorted(ROOT.glob("phases/*/*/docs/en.md")):
        en = key_terms(doc.read_text(), "en")
        ko_doc = doc.with_name("ko.md")
        if not ko_doc.exists():
            raise SystemExit(f"missing {ko_doc}")
        ko = key_terms(ko_doc.read_text(), "ko")
        if len(en) != len(ko):   # terms are paired by position, so both lists must line up
            raise SystemExit(f"{doc.parent.parent.name}: {len(en)} English key terms but {len(ko)} Korean")
        for (name, defn), (_, kdefn) in zip(en, ko):
            found.setdefault(name, (defn, kdefn))
    out = []
    for name, more_en, more_ko in CORE:
        if name not in found:
            raise SystemExit(f"glossary term {name!r} is not a Key Term in any lesson")
        en, ko = found[name]
        tid = "".join(c if c.isalnum() else "-" for c in name.lower()).strip("-")
        out.append({"id": tid, "term": name, "match": [name, *more_en, *more_ko], "en": sentence(en), "ko": ko})
    return out


if __name__ == "__main__":
    data = build()
    (ROOT / "scripts" / "glossary.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    print(len(data), "terms")
