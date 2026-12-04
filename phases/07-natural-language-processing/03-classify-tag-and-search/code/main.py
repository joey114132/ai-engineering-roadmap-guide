# 레슨 07/03: 나이브 베이즈로 글을 분류하고, 같은 모델을 토큰마다 써서 개체를 태깅하고, TF-IDF 로 문서를 검색한다
import math
from collections import Counter, defaultdict

BILL = ["please refund my payment", "i was charged twice this month", "update my credit card on the invoice",
        "the invoice amount is wrong", "cancel my subscription and refund the fee", "why was my card charged"]
TECH = ["the app crashes on startup", "i cannot log in after the update", "the page loads very slowly",
        "error message when i upload a file", "the app freezes when i open settings", "login fails with a timeout error"]
TRAIN = [(t.split(), "billing") for t in BILL] + [(t.split(), "tech") for t in TECH]
TEST = [("charged my card twice for the invoice", "billing"), ("the app crashes with an error after login", "tech"),
        ("refund the wrong payment", "billing"), ("page freezes on upload", "tech"),
        ("my subscription fee looks wrong", "billing"), ("slow startup and timeout", "tech")]
TAGGED = ["Maria|PER flew|O to|O Seoul|LOC on|O friday|O", "Tom|PER lives|O in|O Paris|LOC now|O",
          "Anna|PER will|O fly|O to|O Berlin|LOC soon|O", "we|O met|O Kim|PER in|O Tokyo|LOC today|O",
          "Jo|PER moved|O to|O Rome|LOC last|O year|O"]


def feats(words: list, i: int) -> list:  # clues about one token: capitalised or not, and the word before it
    return [f"cap={words[i][0].isupper()}", f"prev={words[i - 1].lower() if i else '<s>'}"]


TAG_TRAIN = [(feats([p.split("|")[0] for p in s.split()], i), p.split("|")[1])
             for s in TAGGED for i, p in enumerate(s.split())]  # one training example per token


def train(examples):
    """Naive Bayes: count how often each clue appears with each label."""
    cls, cnt = Counter(y for _, y in examples), defaultdict(Counter)
    for f, y in examples:
        cnt[y].update(f)
    return cls, cnt


def probs(model, fs: list) -> dict:
    cls, cnt = model
    vocab = {w for c in cnt.values() for w in c}
    s = {y: math.log(n / sum(cls.values())) + sum(math.log((cnt[y][w] + 1) / (sum(cnt[y].values()) + len(vocab))) for w in fs)
         for y, n in cls.items()}
    z = sum(math.exp(v - max(s.values())) for v in s.values())
    return {y: math.exp(v - max(s.values())) / z for y, v in s.items()}


predict = lambda model, fs: max(probs(model, fs).items(), key=lambda kv: kv[1])[0]


accuracy = lambda model, tests: sum(predict(model, t.split()) == y for t, y in tests)


tag = lambda model, words: [predict(model, feats(words, i)) for i in range(len(words))]


DOCS = ["refund policy: ask for a refund within thirty days", "how to reset your password and log in",
        "update the credit card on your invoice", "the app crashes: clear the cache and restart",
        "cancel a subscription from the account page", "upload a file from the settings page"]


def idf(docs: list) -> dict:
    df = Counter(w for d in docs for w in set(d.split()))  # in how many documents each word appears
    return {w: math.log((1 + len(docs)) / (1 + n)) + 1 for w, n in df.items()}


def vec(text: str, w: dict) -> dict:
    return {t: c * w[t] for t, c in Counter(text.split()).items() if t in w}


def cos(a: dict, b: dict) -> float:
    n = math.hypot(*a.values()) * math.hypot(*b.values())
    return sum(v * b.get(t, 0) for t, v in a.items()) / n if n else 0.0


def search(query: str, docs: list) -> list:
    w = idf(docs)
    return sorted(((i, cos(vec(query, w), vec(d, w))) for i, d in enumerate(docs)), key=lambda p: -p[1])


if __name__ == "__main__":
    clf = train(TRAIN)
    print("tickets right:", accuracy(clf, TEST), "of", len(TEST))
    print("tags:", tag(train(TAG_TRAIN), "Lena moved to Oslo".split()))
    print("search:", [(i, round(s, 2)) for i, s in search("refund my payment", DOCS)[:3]])
