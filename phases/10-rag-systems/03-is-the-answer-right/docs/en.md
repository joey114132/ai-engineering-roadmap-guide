# Is the Answer Right?

> Score the retrieval step and the answer step separately, so a bad answer points to the step to fix.

**Type:** Build   **Prerequisites:** Retrieve and Rerank   **Time:** ~15 minutes

![Cover illustration for Is the Answer Right?](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A RAG system can fail in two places. Picture a student answering from open notes: if the right page is never opened, the answer is wrong, and if the page is open but the student adds a made-up line, the answer is still bad.

One total grade cannot say which happened, so each step gets its own score.

## Key Terms

- **Gold passage**: the passage a person marked as holding the answer to a test question.
- **Recall@k**: the share of test questions whose gold passage appears among the top k results.
- **MRR**: mean reciprocal rank. Each question scores one divided by the rank of its gold passage, and the scores are averaged.
- **Faithfulness**: the share of an answer's sentences that the retrieved passages support. It checks grounding, not truth.

## The Problem

A help bot answers from nine short policy passages. Asked five test questions, it answers most well, but one answer is useless. Was the right passage never found, or found and ignored?

## The Concept

Scoring retrieval and answering separately tells you which step to fix.

[![Five questions scored one by one](../assets/clip.gif)](../assets/clip.mp4)

*Totals build up over five questions. The invented line halves the faithfulness score.*

![Score each step on its own](../assets/diagram-score-steps.gif)

*Retrieval and answering have separate scores.*

![Which step failed](../assets/diagram-triage.gif)

*Three kinds of wrong answer, three different fixes.*

![Gold passage rank and faithfulness](../assets/fig-retrieval-and-faithfulness.gif)

*The question about a broken order never finds its passage.*

<details><summary>The math (optional)</summary>

The gold passages landed at ranks 2, 1, 1, 8 and 1. Recall@1 is 3 / 5 = 0.6 and recall@3 is 4 / 5 = 0.8. MRR is (1/2 + 1 + 1 + 1/8 + 1) / 5 = 0.725.

The broken-order question shares no word with any passage, so every passage scores zero and the order is arbitrary.

A sentence is supported when at least 0.6 of its content words appear in the top three passages. Copying the top passage scores 1.0. Adding "Shipping is always free." leaves one of two sentences supported, so 0.5.

</details>

## Build It

`rank` orders passages by shared rare words. `recall_at_k` and `mrr` turn the gold ranks into two numbers.

```python
def recall_at_k(ranks, k):
    return sum(r <= k for r in ranks) / len(ranks)

def mrr(ranks):
    return sum(1 / r for r in ranks) / len(ranks)

def supported(sentence, context, need=0.6):
    w = words(sentence)
    return len(w & words(context)) / len(w) >= need
```

`faithfulness` splits an answer into sentences and counts the supported ones. A faithful answer can still be wrong: for the first question the top passage is the wrong one, and copying it is faithful to it.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/10-rag-systems/03-is-the-answer-right -q
python3 phases/10-rag-systems/03-is-the-answer-right/code/main.py
```

## Use It

Ragas scores these steps with a language model as judge, so it needs no hand-labelled answers. Run it on the same five questions and compare its faithfulness with ours.

Sources: [RAGAS paper](https://arxiv.org/abs/2309.15217), [Ragas documentation](https://docs.ragas.io/).

## Ship It

`outputs/skill-rag-scorecard.md` builds a small test set and reports recall, MRR and faithfulness per step.

## Exercises

1. Add a sixth question that uses a synonym and predict its rank before running.
2. Set `need` to 0.9 and find which sentences change.
3. Explain why a faithfulness of 1.0 does not mean the first answer is right.
