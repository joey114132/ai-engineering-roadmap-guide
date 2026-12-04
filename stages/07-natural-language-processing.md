# Stage 07: Natural language processing

This stage turns text into numbers and shows how models read those numbers. You learn tokenization, embeddings, attention and the Transformer, then use them for classification, entity extraction and search. The earlier deep learning stage gave you the neural network basics used here, and stage 08 scales the same ideas up into large language models.

**Before you start:** Python, NumPy, and the neural network basics from the earlier deep learning stage (gradients, layers, training loops).
**Rough effort:** 3 to 5 weeks of part-time study (rough estimate).

## Tokenization

**What it is.** Tokenization cuts raw text into pieces called tokens, and each token maps to an integer id in a fixed vocabulary. Modern tokenizers use subwords, so common words stay whole and rare words split into smaller parts. Byte pair encoding (BPE) builds that vocabulary by repeatedly merging the most frequent adjacent pair of symbols.
**Why it matters.** Everything a model sees is a list of token ids. Odd splits explain odd model behavior with numbers, names and non-English text.
**Do this.** Train a tiny BPE on a few lines of text and watch the merges appear. Then compare your splits with a real tokenizer such as the one for GPT-2 from the Hugging Face tokenizers library.

```python
from collections import Counter

def train_bpe(text, n_merges):
    vocab = {tuple(w) + ("</w>",): c for w, c in Counter(text.split()).items()}
    merges = []
    for _ in range(n_merges):
        pairs = Counter()
        for symbols, c in vocab.items():
            for a, b in zip(symbols, symbols[1:]):
                pairs[(a, b)] += c
        if not pairs:
            break
        best = max(pairs, key=pairs.get)
        merges.append(best)
        new_vocab = {}
        for symbols, c in vocab.items():
            out, i = [], 0
            while i < len(symbols):
                if i < len(symbols) - 1 and (symbols[i], symbols[i + 1]) == best:
                    out.append(symbols[i] + symbols[i + 1])
                    i += 2
                else:
                    out.append(symbols[i])
                    i += 1
            new_vocab[tuple(out)] = c
        vocab = new_vocab
    return merges, vocab

merges, vocab = train_bpe("low lower lowest new newer newest wide wider widest", 12)
print(merges)
print(list(vocab))
```

**Tick it when** your script prints merges such as `('s', 't')` followed by `('st', '</w>')`, and you can explain why the end-of-word marker `</w>` is kept as a symbol.
**Read:** [Hugging Face tokenizers docs](https://huggingface.co/docs/tokenizers/index) and the original subword paper, [Neural Machine Translation of Rare Words with Subword Units](https://arxiv.org/abs/1508.07909).

## Word embeddings

**What it is.** An embedding is a list of numbers (a vector) that represents a word, placed so that words used in similar contexts end up close together. Word2vec and GloVe learn these vectors from how often words appear near each other. Closeness is usually measured with cosine similarity.
**Why it matters.** Embeddings are how text becomes input for every later model, and the same idea powers semantic search and retrieval.
**Do this.** Build embeddings the old way, without a neural network. Count which words appear near each other, turn the counts into positive pointwise mutual information (PPMI), and compress with SVD.

```python
import numpy as np

docs = ["king rules the kingdom", "queen rules the kingdom", "man walks the dog",
        "woman walks the dog", "dog chases the cat", "cat chases the mouse"]
words = sorted({w for d in docs for w in d.split()})
ix = {w: i for i, w in enumerate(words)}
C = np.zeros((len(words), len(words)))
for d in docs:
    toks = d.split()
    for i, w in enumerate(toks):
        for j in range(max(0, i - 2), min(len(toks), i + 3)):
            if i != j:
                C[ix[w], ix[toks[j]]] += 1
p = C / C.sum()
pw = p.sum(1, keepdims=True) * p.sum(0, keepdims=True)
ppmi = np.maximum(np.log((p + 1e-12) / (pw + 1e-12)), 0)
U, S, _ = np.linalg.svd(ppmi)
E = U[:, :3] * S[:3]

def cos(a, b):
    a, b = E[ix[a]], E[ix[b]]
    return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))

print("king~queen", round(cos("king", "queen"), 2))
print("king~dog", round(cos("king", "dog"), 2))
```

**Tick it when** `king~queen` prints a clearly higher value than `king~dog`, and you can say why king and queen score so high (they appear in the same contexts).
**Read:** [Efficient Estimation of Word Representations in Vector Space (word2vec)](https://arxiv.org/abs/1301.3781) and [GloVe: Global Vectors for Word Representation](https://aclanthology.org/D14-1162/).

## Attention mechanisms

**What it is.** Attention lets a model decide, for each position, how much to look at every other position. Each token produces a query, a key and a value vector. The query is compared with all keys, the scores go through a softmax, and the output is the weighted sum of the values.
**Why it matters.** Attention replaced recurrence in modern NLP. It handles long-range links in text and it runs in parallel on GPUs.
**Do this.** Write scaled dot-product attention in NumPy and check its properties. Then remove the division by the square root of the key size and see what happens to the softmax.

```python
import numpy as np

def softmax(x):
    e = np.exp(x - x.max(-1, keepdims=True))
    return e / e.sum(-1, keepdims=True)

def attention(Q, K, V, scale=True):
    scores = Q @ K.T
    if scale:
        scores = scores / np.sqrt(K.shape[-1])
    w = softmax(scores)
    return w @ V, w

rng = np.random.default_rng(0)
Q, K, V = (rng.normal(size=(5, 64)) for _ in range(3))
out, w = attention(Q, K, V)
print(out.shape, w.sum(-1))
print("max weight scaled:", w.max().round(2))
print("max weight unscaled:", attention(Q, K, V, scale=False)[1].max().round(2))
```

**Tick it when** the weight rows sum to 1 and you can explain, from the printed numbers, why the unscaled version gives near one-hot weights.
**Read:** [Neural Machine Translation by Jointly Learning to Align and Translate](https://arxiv.org/abs/1409.0473) for the original idea, and [Attention Is All You Need](https://arxiv.org/abs/1706.03762) for the version used today.

## Transformer architecture

**What it is.** A Transformer stacks identical blocks. Each block has self-attention, a small feed-forward network, residual connections and layer normalization. Position information is added to the embeddings, and a causal mask stops a token from seeing the tokens after it in decoder-style models.
**Why it matters.** Every large language model in stage 08 is a Transformer, so reading its code is the fastest route to understanding the rest of the roadmap.
**Do this.** Build one decoder block in NumPy with a causal mask. Then prove the mask works: change the last token and confirm that earlier outputs do not move.

```python
import numpy as np

rng = np.random.default_rng(0)
d, T = 16, 6
Wq, Wk, Wv, Wo = (rng.normal(size=(d, d)) * 0.2 for _ in range(4))
W1, W2 = rng.normal(size=(d, 4 * d)) * 0.2, rng.normal(size=(4 * d, d)) * 0.2

def ln(x):
    return (x - x.mean(-1, keepdims=True)) / (x.std(-1, keepdims=True) + 1e-5)

def block(x):
    q, k, v = x @ Wq, x @ Wk, x @ Wv
    s = q @ k.T / np.sqrt(d)
    s[np.triu_indices(len(x), 1)] = -1e9          # causal mask
    w = np.exp(s - s.max(-1, keepdims=True))
    w /= w.sum(-1, keepdims=True)
    x = ln(x + (w @ v) @ Wo)
    return ln(x + np.maximum(x @ W1, 0) @ W2)

x = rng.normal(size=(T, d))
y1 = block(x)
x2 = x.copy()
x2[-1] += 5.0
y2 = block(x2)
print("earlier rows unchanged:", np.allclose(y1[:-1], y2[:-1]))
print("last row changed:", not np.allclose(y1[-1], y2[-1]))
```

**Tick it when** both lines print `True`, and you can draw the block and name its four parts without looking.
**Read:** [Attention Is All You Need](https://arxiv.org/abs/1706.03762) and the [Hugging Face Transformers docs](https://huggingface.co/docs/transformers/index).

## Text classification

**What it is.** Text classification assigns a label to a piece of text, such as spam or not spam, or positive or negative. The classic recipe turns text into TF-IDF features and fits a linear model. The modern recipe fine-tunes a pretrained Transformer.
**Why it matters.** It is the most common NLP task in production, and a TF-IDF baseline is the number every fancier model must beat.
**Do this.** Fit a TF-IDF plus logistic regression pipeline on a tiny labeled set, then try two new sentences. Write the baseline accuracy down before you ever try a Transformer.

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

texts = ["great movie, loved it", "wonderful acting and story", "a delight from start to end",
         "terrible plot, waste of time", "boring and far too long", "awful, I hated it"]
labels = ["pos", "pos", "pos", "neg", "neg", "neg"]
clf = make_pipeline(TfidfVectorizer(ngram_range=(1, 2)), LogisticRegression())
clf.fit(texts, labels)
print(clf.predict(["what a wonderful story", "boring waste of time"]))
```

**Tick it when** the script prints `pos` for the first sentence and `neg` for the second, and you can name one sentence your model gets wrong and say why.
**Read:** [scikit-learn: text feature extraction](https://scikit-learn.org/stable/modules/feature_extraction.html) and [Hugging Face: sequence classification](https://huggingface.co/docs/transformers/tasks/sequence_classification).

## Named entity recognition

**What it is.** Named entity recognition (NER) finds spans of text that name things such as people, organizations, places and dates, and gives each span a type. It is framed as tagging every token. Pretrained models handle it well, and you fine-tune only when your entity types are unusual.
**Why it matters.** NER feeds knowledge graphs, document redaction, search filters and form extraction, which are everyday jobs in AI products.
**Do this.** Run a pretrained NER pipeline on a paragraph that mixes company names, places and dates, then list what it misses. The Hugging Face pipeline downloads a model the first time you run it.

```python
from transformers import pipeline

ner = pipeline("token-classification", model="dslim/bert-base-NER",
               aggregation_strategy="simple")
text = "Sundar Pichai announced in Seoul that Google will open a lab with KAIST in March."
for e in ner(text):
    print(e["entity_group"], e["word"], round(float(e["score"]), 2))
```

**Tick it when** you have a list of at least five entities with their types, and a written note on one error and what kind of training data would fix it.
**Read:** [spaCy: named entities](https://spacy.io/usage/linguistic-features) and [Hugging Face: token classification](https://huggingface.co/docs/transformers/tasks/token_classification).

## Semantic search

**What it is.** Semantic search finds text by meaning instead of by shared words. You embed every document once, embed the query at search time, and return the nearest documents by cosine similarity. A sentence embedding model produces one vector per sentence or passage. Because the document vectors are computed ahead of time, a query costs one embedding plus one similarity search, which is why this scales to millions of documents.
**Why it matters.** It is the retrieval half of retrieval-augmented generation (stage 10), and it is also a strong feature on its own.
**Do this.** Embed ten short documents and search them with a query that shares no words with the best answer.

```python
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
docs = ["How to reset a forgotten password", "Opening hours of the Seoul office",
        "Steps to recover account access", "Quarterly revenue grew by ten percent",
        "Where to park a bicycle at work"]
q = "I can't log in anymore"
hits = util.semantic_search(model.encode(q, convert_to_tensor=True),
                            model.encode(docs, convert_to_tensor=True), top_k=3)[0]
for h in hits:
    print(round(h["score"], 2), docs[h["corpus_id"]])
```

**Tick it when** the two account-access documents rank first even though the query shares almost no words with them.
**Read:** [Sentence Transformers: semantic search](https://www.sbert.net/examples/applications/semantic-search/README.html) and [Sentence-BERT](https://arxiv.org/abs/1908.10084).

## Stage project

Build a small support-ticket triage tool that classifies tickets and finds similar past tickets. Use any public or self-written set of 100 or more short texts with labels. Half a day to one day.

1. Split the data into train and test sets, and train a TF-IDF plus logistic regression classifier. Record test accuracy as the baseline.
2. Fine-tune or reuse a pretrained Transformer classifier and compare it with the baseline on the same test set.
3. Run an NER pipeline over the tickets and store product names and dates as extra fields.
4. Embed all tickets with a sentence embedding model, then write a `similar(ticket_text)` function that returns the three nearest past tickets.

**Done when** one script prints baseline accuracy, Transformer accuracy, the entities of one ticket and its three nearest tickets, and you can say which tickets the model confuses and why.
