# A Recommender

> Build three recommenders on a likes matrix, hide one liked item per user, and keep only what beats the popularity baseline.

**Type:** Build   **Prerequisites:** 18/02 A Knowledge Assistant   **Time:** ~15 minutes

![Cover illustration for A Recommender](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A recommender guesses what you will like next. Picture a shop assistant who looks at your picks and points at what similar shoppers chose. To test the assistant fairly, secretly hide one thing you liked and see if it shows up. The lazy rival is a sign saying "most popular items". If the assistant cannot beat the sign, send the assistant home.

## Key Terms

- **Popularity baseline**: a recommender that shows every user the items with the most likes overall.
- **Hold-out**: a liked item hidden from the data on purpose, so it can test the recommender.
- **Hit rate at k**: the share of users whose hidden item appears in their top k recommended items.
- **Item-item similarity**: a score saying two items are alike because the same users like both.
- **Matrix factorization**: splitting the likes matrix into small hidden factors for users and items, then rebuilding scores from them.

## The Problem

You have a matrix of who liked what. Which method should you ship, and how do you know it is better than showing the most popular items?

## The Concept

Compare every method on the same hidden items, and never recommend something the user already liked.

[![One user's liked items, a hidden item, and each method's top ten](../assets/clip.gif)](../assets/clip.mp4)

*Blue squares are liked items and the dashed box is the hidden one. Only item-item catches it for this user.*

![Hide one like per user, score, then count hits](../assets/diagram-holdout-flow.png)

*The model never sees the hidden item.*

![Item-item passes the popularity bar and plain SVD does not](../assets/diagram-popularity-gate.png)

*The baseline is the bar.*

![Hit rate for three methods at three list lengths](../assets/fig-hit-rate-by-method.png)

*At top 5 item-item only ties. From top 10 it leads.*

<details><summary>The math (optional)</summary>

The likes are synthetic: 300 users, 60 items, four taste groups and six items that almost everyone likes. 289 users have at least 3 likes, so 289 items are hidden.

At top 10 the hits are 126 for popularity, 174 for item-item and 119 for plain SVD, which is 0.44, 0.60 and 0.41. At top 5 they are 102, 104 and 81. At top 20 they are 166, 236 and 179.

With 289 users the error of a rate near 0.44 is about 0.03. The gap of 0.17 at top 10 is far larger, and the 2 hits at top 5 are noise.

</details>

## Build It

Score every item for every user, mask the items they already like, and take the top ten.

```python
def item_item(train):
    norm = np.linalg.norm(train, axis=0) + 1e-9
    sim = (train.T @ train) / np.outer(norm, norm)
    np.fill_diagonal(sim, 0)
    return train @ sim

def top_k(scores, train, k=10):
    s = scores.copy()
    s[train > 0] = -np.inf
    return np.argsort(-s, axis=1)[:, :k]
```

`top_k` also gives a user with no likes the popularity list, because every score of theirs is zero.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/18-real-world-ai-projects/04-a-recommender -q
python3 phases/18-real-world-ai-projects/04-a-recommender/code/main.py
```

## Use It

Real data such as MovieLens and library models such as `implicit` plug into the same check: hold one out, compute hit rate, compare with popularity.

Sources: [GroupLens MovieLens datasets](https://grouplens.org/datasets/movielens/),
[implicit docs](https://benfred.github.io/implicit/),
[Neural Collaborative Filtering](https://arxiv.org/abs/1708.05031).

## Ship It

`outputs/skill-recommender-baseline-check.md` reviews a recommender for a hold-out, a popularity baseline and seen-item filtering.

## Exercises

1. Change the SVD rank from 4 to 2 and 8, and write down which ranks beat popularity at top 10.
2. Add a user with no likes and check what they get.
3. Run `compare` on five seeds and report the range of the gap.
