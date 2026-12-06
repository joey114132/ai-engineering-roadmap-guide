# Classify, Tag and Search

> Three everyday text jobs, one counting idea underneath.

**Type:** Build   **Prerequisites:** tokens and embeddings, attention   **Time:** ~15 minutes

![Cover illustration for Classify, Tag and Search](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A help desk gets thousands of messages. Someone has to sort them, pick out the names and places inside, and find the old answer that fits a new question.

You can do all three by counting. Count which words go with which label, which clues go with which name, and which words are rare enough to be worth matching.

## Key Terms

- **Classification**: giving a whole text one label, such as billing or tech.
- **Entity tagging**: giving each word a tag, such as person, place or none.
- **TF-IDF**: a word weight that is high for a word frequent in one document but rare across all documents.
- **Cosine similarity**: how closely two vectors point the same way, from 0 to 1 for weights that are never negative.
- **Semantic search**: finding documents by meaning, not shared words, usually through embeddings.

## The Problem

Messages arrive faster than people can read them. A new city or customer name appears that no list has seen, and a customer asks for a refund in words your help pages never use. What is the smallest tool that handles each case?

## The Concept

Each job turns text into counts, then compares counts: a label wins, a tag wins, or a document scores highest.

[![Adding query words reorders the search results](../assets/clip.gif)](../assets/clip.mp4)

*Each added word moves the best match.*

![One naive Bayes model labels texts and tags tokens](../assets/diagram-one-model.gif)

*The same model can label a text or tag a token.*

![TF-IDF weights, cosine scores, then a sorted list](../assets/diagram-tfidf-search.gif)

*Search turns a query into a ranked list.*

![Probability of the true label, and idf weights](../assets/fig-probability-and-idf.gif)

*Blue is billing, orange is tech, and rare words weigh more.*

<details><summary>The math (optional)</summary>

Naive Bayes picks the label with the highest `log P(label) + Σ log P(word | label)`, with 1 added to every count so no word has zero chance. For "refund my card" the billing probability is 0.98, and 6 of 6 held-out tickets are right.

The weight is `idf = ln((1 + N) / (1 + df)) + 1`. With 6 documents, `refund` has weight 2.25 and `the` 1.34. Cosine is the dot product divided by the two lengths.

</details>

## Build It

The same counting model labels texts, and tags tokens from two clues: capitalised or not, and the word before.

```python
def train(examples):
    cls, cnt = Counter(y for _, y in examples), defaultdict(Counter)
    for f, y in examples:
        cnt[y].update(f)
    return cls, cnt

def search(query, docs):
    w = idf(docs)
    return sorted(((i, cos(vec(query, w), vec(d, w))) for i, d in enumerate(docs)), key=lambda p: -p[1])
```

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/07-natural-language-processing/03-classify-tag-and-search -q
python3 phases/07-natural-language-processing/03-classify-tag-and-search/code/main.py
```

## Use It

scikit-learn's `TfidfVectorizer` builds the same vectors, and spaCy ships a trained tagger. For meaning-based search, sentence-transformers embeds a query and documents so a paraphrase with no shared word still matches.

Sources: [scikit-learn text features](https://scikit-learn.org/stable/modules/feature_extraction.html),
[spaCy linguistic features](https://spacy.io/usage/linguistic-features),
[Sentence-BERT](https://arxiv.org/abs/1908.10084),
[semantic search guide](https://www.sbert.net/examples/applications/semantic-search/README.html).

## Ship It

`outputs/skill-text-task-picker.md` helps you choose between a label, a tag or a search for a new text problem.

## Exercises

1. Search for "get my money back" and say why every score is 0.
2. Tag "Omar visited Cairo" and say what the model got wrong and why.
3. Add three new billing tickets to `BILL` and see whether the weakest test ticket improves.
