# Stage 02: Programming fundamentals

This stage gives you the everyday tools of a software engineer: Python, SQL, basic data structures, classes, version control and the Linux shell. Most readers will know some of it already, so treat it as a checklist and skip what you can already do under a time limit. It turns the ideas of stage 01 into running code and prepares stage 03, where Python becomes the language of data and models.

**Before you start:** stage 01 is helpful, not required. You need a computer with Python 3 and a terminal.
**Rough effort:** about 3 to 6 weeks part-time (rough; much less if you already code daily).

## Python

**What it is.** Python is a general-purpose language where readable code is the goal. You write functions, loops, comprehensions and modules, and the standard library covers files, text, dates and data structures. Type hints document what a function expects, and tools can check them.
**Why it matters.** Nearly all AI tooling is written in or driven from Python. Fluent Python means you spend your time on the model, not on fighting the language.
**Do this.** Write a script that counts the most common words in a text file, with a function, type hints, a `__main__` guard and a venv for the project.

```python
import re
from collections import Counter
from pathlib import Path

def top_words(text: str, k: int = 3) -> list[tuple[str, int]]:
    words = re.findall(r"[a-z']+", text.lower())
    return Counter(words).most_common(k)

if __name__ == "__main__":
    sample = Path("notes.txt")
    sample.write_text("the cat and the dog and the bird")
    print(top_words(sample.read_text()))
```

**Tick it when** the script prints `[('the', 3), ('and', 2), ('cat', 1)]` and runs from a fresh virtual environment you created with `python3 -m venv`.
**Read:** [The Python Tutorial](https://docs.python.org/3/tutorial/).

## SQL

**What it is.** SQL (Structured Query Language) is how you ask questions of tables. You select columns, filter rows, join tables on a shared key, group rows and aggregate them. Window functions add running totals and rankings without collapsing rows.
**Why it matters.** Training data, logs and experiment results usually live in databases. Being able to write a join and a group-by yourself saves days of waiting on someone else.
**Do this.** Use Python's built-in `sqlite3` to make a small table of experiment runs, then rank models by mean accuracy with a window function.

```python
import sqlite3
con = sqlite3.connect(":memory:")
con.executescript("""
CREATE TABLE runs(id INTEGER PRIMARY KEY, model TEXT, dataset TEXT, acc REAL);
INSERT INTO runs(model, dataset, acc) VALUES
  ('a','x',0.81), ('a','y',0.75), ('b','x',0.86), ('b','y',0.79), ('c','x',0.83);
""")
query = """
SELECT model, COUNT(*) AS n, ROUND(AVG(acc), 3) AS mean_acc,
       RANK() OVER (ORDER BY AVG(acc) DESC) AS rnk
FROM runs GROUP BY model ORDER BY rnk
"""
for row in con.execute(query):
    print(row)
```

**Tick it when** model `c` ranks first with a single run, and you can say why that ranking is misleading.
**Read:** [SQLite SELECT syntax](https://www.sqlite.org/lang_select.html) and [the sqlite3 module](https://docs.python.org/3/library/sqlite3.html).

## Data structures & algorithms

**What it is.** A data structure is a way to organise data so some operations are fast: lists, hash maps, sets, heaps, trees, graphs. An algorithm is a procedure that works on them. Big-O notation describes how the cost grows as the input grows.
**Why it matters.** Data pipelines and inference servers handle millions of items. Choosing a heap over a full sort, or a set over a list lookup, is the difference between seconds and hours.
**Do this.** Find the five largest values among 500,000 numbers two ways, check that they agree, and time both. Then use binary search to locate the median.

```python
import bisect, heapq, random, time
random.seed(0)
data = [random.random() for _ in range(500_000)]
t = time.perf_counter(); a = sorted(data)[-5:]; t_sort = time.perf_counter() - t
t = time.perf_counter(); b = heapq.nlargest(5, data); t_heap = time.perf_counter() - t
print(sorted(b) == a, round(t_sort, 3), round(t_heap, 3))
print(round(bisect.bisect_left(sorted(data), 0.5) / len(data), 2))
```

**Tick it when** the first value is `True`, the heap is faster, and you can state each method's cost in Big-O terms.
**Read:** [Open Data Structures](https://opendatastructures.org/) and [the heapq module](https://docs.python.org/3/library/heapq.html).

## Object-oriented programming

**What it is.** Object-oriented programming bundles data and the functions that use it into classes. A class defines state and methods, subclasses specialise it, and an abstract base class states what every subclass must provide. A dataclass removes the boilerplate for classes that mostly hold data.
**Why it matters.** Machine learning libraries expose models as objects with `fit` and `predict`. Writing one yourself shows you why that interface exists and lets you plug your own code into any library that expects it.
**Do this.** Define an abstract `Model` with `fit` and `predict`, then implement a mean predictor and a one-variable line fit as dataclasses.

```python
from abc import ABC, abstractmethod
from dataclasses import dataclass

class Model(ABC):
    @abstractmethod
    def fit(self, xs, ys): ...
    @abstractmethod
    def predict(self, x): ...

@dataclass
class MeanModel(Model):
    mean: float = 0.0
    def fit(self, xs, ys):
        self.mean = sum(ys) / len(ys)
        return self
    def predict(self, x):
        return self.mean

@dataclass
class LineModel(Model):
    slope: float = 0.0
    intercept: float = 0.0
    def fit(self, xs, ys):
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        self.slope = (sum((x - mx) * (y - my) for x, y in zip(xs, ys))
                      / sum((x - mx) ** 2 for x in xs))
        self.intercept = my - self.slope * mx
        return self
    def predict(self, x):
        return self.slope * x + self.intercept
```

**Tick it when** `LineModel().fit([1,2,3,4],[2.1,3.9,6.2,7.8]).predict(5)` is close to 9.85 and instantiating `Model()` raises an error.
**Read:** [Python tutorial, classes](https://docs.python.org/3/tutorial/classes.html) and [the dataclasses module](https://docs.python.org/3/library/dataclasses.html).

## Git & GitHub

**What it is.** Git records snapshots of your project so you can see history, undo mistakes and work in parallel on branches. GitHub is a website that hosts git repositories and adds pull requests, where changes are reviewed before they merge.
**Why it matters.** Experiments, data code and model code all change often. Without version control you cannot say which code produced which result, and you cannot collaborate.
**Do this.** Create a repository, make a deliberate merge conflict, and resolve it by hand.

```bash
git init -b main demo && cd demo
echo "v1" > notes.txt && git add notes.txt && git commit -m "add notes"
git switch -c edit-a
echo "v2" > notes.txt && git commit -am "edit on branch"
git switch main
echo "v3" > notes.txt && git commit -am "edit on main"
git merge edit-a
```

The merge stops with a conflict. Open `notes.txt`, remove the markers, keep what you want, then run `git add notes.txt && git commit`.

**Tick it when** `git log --oneline --graph` shows the merge commit and you have pushed the repository to GitHub and opened one pull request against yourself.
**Read:** [Pro Git](https://git-scm.com/book/en/v2) and [GitHub's Hello World guide](https://docs.github.com/en/get-started/start-your-journey/hello-world).

## Linux & command line

**What it is.** The shell is a text interface to the operating system. You move around with `cd` and `ls`, search with `grep` and `find`, and connect small programs with pipes so that one program's output feeds the next. Permissions, processes and environment variables are the other basics.
**Why it matters.** Training jobs, servers and cloud machines are almost all Linux, and you will reach them over SSH. Pipes let you answer questions about logs and datasets in seconds.
**Do this.** Make a small log file, then use one pipeline to list the most frequent error messages.

```bash
cat > log.txt <<'EOF'
2026-01-01 INFO start
2026-01-01 ERROR timeout db
2026-01-01 ERROR disk full
2026-01-02 ERROR timeout db
2026-01-02 INFO done
EOF
grep ERROR log.txt | cut -d' ' -f3- | sort | uniq -c | sort -rn | head -3
```

**Tick it when** the pipeline prints `2 timeout db` first, and you can explain what each stage of the pipe does.
**Read:** [The Linux Command Line](https://linuxcommand.org/tlcl.php) and [the Linux man-pages](https://man7.org/linux/man-pages/index.html).

## Stage project

Build a small command-line experiment tracker and publish it.

1. Create a GitHub repository, clone it, and make a virtual environment. Commit a `.gitignore` and a README first.
2. Write a `Run` dataclass and a `Tracker` class that stores runs (model, dataset, accuracy) in a SQLite file.
3. Add an `argparse` command line with two commands: `add` to record a run and `top --k 3` to print the best runs using a SQL query.
4. Write five `pytest` tests that use an in-memory database, including one for an empty table.
5. Work on a branch, open a pull request, review your own diff, and merge it.

Done when `pytest` passes, `python tracker.py top --k 3` prints ranked rows from real data, and the repository shows at least five commits and one merged pull request.
