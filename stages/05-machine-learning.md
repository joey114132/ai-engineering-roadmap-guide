# Stage 05: Machine learning

This stage teaches the classic ideas behind learning from data: models that learn from labelled examples, models that find structure without labels, and agents that learn from reward. It also covers the part that decides whether your results can be trusted, which is evaluation and tuning. It uses the cleaned, feature-ready data from stage 04 and the scikit-learn habits from stage 03, and it prepares you for stage 06, where the same ideas are applied with neural networks.

**Before you start:** stages 01 to 04, especially probability, gradient descent and scikit-learn pipelines.
**Rough effort:** about 5 to 8 weeks part-time (rough).

## Supervised learning

**What it is.** In supervised learning you give the algorithm inputs paired with the correct outputs (labels). It learns a function that predicts the label for new inputs. You judge it on data it never saw during training.
**Why it matters.** Most deployed machine learning is supervised: spam filters, fraud scores, demand forecasts, image classifiers. The workflow of split, fit, compare to a baseline carries over to deep learning unchanged.
**Do this.** Compare a trivial baseline with a random forest on a bundled dataset. A model that cannot beat "always predict the most common class" has learned nothing.

```python
from sklearn.datasets import load_breast_cancer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

X, y = load_breast_cancer(return_X_y=True)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)
for m in (DummyClassifier(strategy="most_frequent"),
          RandomForestClassifier(n_estimators=100, random_state=0)):
    print(type(m).__name__, m.fit(Xtr, ytr).score(Xte, yte))
```

**Tick it when** the forest clearly beats the dummy and you can say what the dummy's score equals in terms of class balance.
**Read:** [scikit-learn, supervised learning](https://scikit-learn.org/stable/supervised_learning.html) and [An Introduction to Statistical Learning](https://www.statlearning.com/).

## Unsupervised learning

**What it is.** Unsupervised learning looks for structure in data without labels: groups of similar items, directions of greatest variation, unusual points. Dimensionality reduction such as PCA compresses many columns into a few that keep most of the variation.
**Why it matters.** Labels are expensive, while unlabelled data is plentiful. Unsupervised methods help you explore a dataset, compress it, spot anomalies and build the representations that later stages rely on.
**Do this.** Run PCA on the 64-pixel digit images. Find how many components keep 90% of the variance, then measure the reconstruction error.

```python
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA

X, _ = load_digits(return_X_y=True)
pca = PCA(n_components=0.9, svd_solver="full").fit(X)
print(X.shape[1], "->", pca.n_components_)
Xr = pca.inverse_transform(pca.transform(X))
print(((X - Xr) ** 2).mean())
```

**Tick it when** you see how many of the 64 columns survive and can explain, in terms of the SVD from stage 01, what PCA is doing.
**Read:** [scikit-learn, unsupervised learning](https://scikit-learn.org/stable/unsupervised_learning.html) and [Decomposing signals in components (PCA)](https://scikit-learn.org/stable/modules/decomposition.html).

## Reinforcement learning

**What it is.** In reinforcement learning an agent acts in an environment, receives rewards and learns a policy that maximises the total reward over time. Q-learning keeps a table of how good each action is in each state and updates it after every step, using the reward plus the best value of the next state.
**Why it matters.** It underlies robot control, game agents and the reward-based tuning of language models. Even if you never use it directly, the vocabulary of states, actions, rewards and policies recurs everywhere.
**Do this.** Teach an agent to walk right along a corridor of six cells to reach a reward. The code uses only NumPy.

```python
import numpy as np
rng = np.random.default_rng(0)
N = 6                                  # states 0..5, the goal is state 5
Q = np.zeros((N, 2))                   # actions: 0 = left, 1 = right
alpha, gamma, eps = 0.5, 0.9, 0.2
for episode in range(300):
    s = 0
    while s != N - 1:
        a = int(rng.integers(2)) if rng.random() < eps else int(Q[s].argmax())
        s2 = max(0, s - 1) if a == 0 else s + 1
        r = 1.0 if s2 == N - 1 else 0.0
        Q[s, a] += alpha * (r + gamma * Q[s2].max() - Q[s, a])
        s = s2
print(Q.argmax(axis=1)[:-1])           # expect all ones: always go right
```

**Tick it when** the learned action is `1` in every non-goal state, and `Q[0].max()` is close to `gamma ** 4`, and you can say why.
**Read:** [Reinforcement Learning: An Introduction (Sutton and Barto)](http://incompleteideas.net/book/the-book-2nd.html) and [Gymnasium documentation](https://gymnasium.farama.org/).

## Regression & classification

**What it is.** Regression predicts a number, such as a price. Classification predicts a category, such as spam or not spam, and usually also gives a probability. Linear regression and logistic regression are the standard first models for each.
**Why it matters.** They are fast, hard to break and easy to explain, so they make strong baselines. Their weights tell you which inputs matter, which is something many bigger models cannot offer.
**Do this.** Fit a linear regression on the diabetes data and report R-squared. Then fit a scaled logistic regression on the breast cancer data and look at predicted probabilities.

```python
from sklearn.datasets import load_breast_cancer, load_diabetes
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_diabetes(return_X_y=True)
Xtr, Xte, ytr, yte = train_test_split(X, y, random_state=0)
print("R2", LinearRegression().fit(Xtr, ytr).score(Xte, yte))

X, y = load_breast_cancer(return_X_y=True)
Xtr, Xte, ytr, yte = train_test_split(X, y, random_state=0, stratify=y)
clf = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(Xtr, ytr)
print("acc", clf.score(Xte, yte))
print(clf.predict_proba(Xte[:3]).round(3))
```

**Tick it when** you can explain why `score` means R-squared in one case and accuracy in the other, and you have changed the decision threshold from 0.5 and watched recall move.
**Read:** [scikit-learn, linear models](https://scikit-learn.org/stable/modules/linear_model.html) and [The Elements of Statistical Learning](https://hastie.su.domains/ElemStatLearn/).

## Clustering

**What it is.** Clustering groups items so that members of a group are more alike than members of different groups. K-means picks `k` centres, assigns each point to its nearest centre and moves the centres until nothing changes. You choose `k`, and the data does not tell you the right value.
**Why it matters.** It is used for customer segments, grouping documents and finding prototypes. It also shows a recurring lesson: with no labels, you must decide for yourself what a good result looks like.
**Do this.** Generate four blobs, run k-means for `k` from 2 to 7 and compute the silhouette score for each.

```python
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs
from sklearn.metrics import silhouette_score

X, _ = make_blobs(n_samples=600, centers=4, cluster_std=1.0, random_state=0)
for k in range(2, 8):
    labels = KMeans(n_clusters=k, n_init=10, random_state=0).fit_predict(X)
    print(k, round(silhouette_score(X, labels), 3))
```

**Tick it when** you see which `k` scores highest and have then rerun it with `cluster_std=3.0` to see the choice get harder.
**Read:** [scikit-learn, clustering](https://scikit-learn.org/stable/modules/clustering.html) and [the silhouette analysis example](https://scikit-learn.org/stable/auto_examples/cluster/plot_kmeans_silhouette_analysis.html).

## Model evaluation

**What it is.** Evaluation measures how well a model will work on data it has not seen. Accuracy counts correct answers, while precision, recall, F1 and ROC AUC describe the types of mistakes. Cross-validation repeats the split several times to estimate how much the score varies.
**Why it matters.** A model with 95% accuracy can be useless if only 5% of cases matter. Choosing the right metric before training is how you avoid shipping a model that looks good and does nothing.
**Do this.** Train a classifier on a 95/5 imbalanced dataset. Compare accuracy with the full classification report and ROC AUC.

```python
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, roc_auc_score
from sklearn.model_selection import train_test_split

X, y = make_classification(n_samples=5000, weights=[0.95], random_state=0)
Xtr, Xte, ytr, yte = train_test_split(X, y, stratify=y, random_state=0)
m = LogisticRegression(max_iter=1000).fit(Xtr, ytr)
print(classification_report(yte, m.predict(Xte)))
print("AUC", roc_auc_score(yte, m.predict_proba(Xte)[:, 1]))
```

**Tick it when** you can point to the recall of the rare class in the report and explain why it is lower than the overall accuracy.
**Read:** [scikit-learn, metrics and scoring](https://scikit-learn.org/stable/modules/model_evaluation.html) and [cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html).

## Hyperparameter tuning

**What it is.** Hyperparameters are settings you choose before training, such as tree depth, regularisation strength or learning rate. Tuning tries many settings and keeps the best by cross-validated score. Random search samples settings instead of walking a full grid, and it usually finds good values faster.
**Why it matters.** The right settings can move a model from mediocre to strong. The risk is overfitting to your validation data, so the final number must come from a test set you touched once.
**Do this.** Random-search an SVM's `C` and `gamma` with a scaler in the pipeline, then compare the cross-validated best score with a clean hold-out score.

```python
from scipy.stats import loguniform
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import RandomizedSearchCV, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

X, y = load_breast_cancer(return_X_y=True)
Xtr, Xte, ytr, yte = train_test_split(X, y, random_state=0, stratify=y)
pipe = make_pipeline(StandardScaler(), SVC())
space = {"svc__C": loguniform(1e-2, 1e2), "svc__gamma": loguniform(1e-4, 1e-1)}
search = RandomizedSearchCV(pipe, space, n_iter=20, cv=5, random_state=0, n_jobs=-1)
search.fit(Xtr, ytr)
print(search.best_params_, round(search.best_score_, 3), round(search.score(Xte, yte), 3))
```

**Tick it when** you can explain why the last two numbers are not the same kind of number, and which one you would report.
**Read:** [scikit-learn, tuning hyperparameters](https://scikit-learn.org/stable/modules/grid_search.html) and [Random Search for Hyper-Parameter Optimization](https://www.jmlr.org/papers/v13/bergstra12a.html).

## Stage project

Run an honest model comparison on one tabular dataset.

1. Choose a dataset (for example breast cancer or digits from scikit-learn). Split off a test set once, lock it away and do not touch it until step 4.
2. Build a baseline (`DummyClassifier`), logistic regression, a random forest and `HistGradientBoostingClassifier`, each inside a pipeline. Score them with five-fold cross-validation and record mean and standard deviation.
3. Tune the best two with `RandomizedSearchCV` on the training set only.
4. Evaluate the single winner on the test set once. Report accuracy, a classification report and ROC AUC where the task allows.
5. Run PCA to two components and k-means with `k` equal to the number of classes. Plot them, and report `adjusted_rand_score` against the true labels.

Done when your report has one table of cross-validated scores with standard deviations, one test-set number for the final model, and one paragraph on what the unsupervised view did and did not show.
