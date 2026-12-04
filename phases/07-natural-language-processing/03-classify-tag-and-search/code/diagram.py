# 레슨 07/03 도해: 분류와 태깅이 같은 모델을 공유하는 모습과, TF-IDF 검색이 질의를 순위로 바꾸는 길을 그린다
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "scripts"))
from excal import Diagram  # noqa: E402

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"


def one_model():
    d = Diagram(numbered=True)
    d.title("One model, two jobs")
    a = d.box("Clues\nwords or\nneighbours", 0, 0, "blue")
    b = d.box("Naive Bayes\ncount and compare", 1, 0, "purple")
    c = d.box("Label per text\nbilling or tech", 2, 0, "green")
    e = d.box("Tag per token\nPER, LOC, O", 2, 1, "orange")
    d.arrow(a, b)
    d.arrow(b, c, label="whole text")
    d.arrow(b, e, label="each token")
    d.save(OUT / "diagram-one-model.excalidraw")


def search():
    d = Diagram(numbered=True)
    d.title("Search by TF-IDF")
    a = d.box("Weigh words\nrare means high", 0, 0, "blue")
    b = d.box("Vector for the\nquery and each doc", 1, 0, "purple")
    c = d.box("Cosine score\nsort high to low", 2, 0, "green")
    d.arrow(a, b)
    d.arrow(b, c)
    d.note("A paraphrase with no shared word scores 0.", near=c, side="b")
    d.save(OUT / "diagram-tfidf-search.excalidraw")


if __name__ == "__main__":
    one_model()
    search()
