# 분류와 태깅과 검색 (Classify, Tag and Search)

> 흔한 글 작업 세 가지가 밑바닥에서는 같은 세기 아이디어입니다.

**유형:** 만들기   **선수 지식:** 토큰과 임베딩, 어텐션   **시간:** 약 15분

![분류와 태깅과 검색 (Classify, Tag and Search) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

고객센터에는 메시지가 수천 개 들어와요. 누군가 그것을 분류하고 안에 든 이름과 장소를 짚고 새 질문에 맞는 옛 답을 찾아야 해요.

세 가지 모두 세어서 할 수 있어요. 어떤 낱말이 어떤 라벨과 함께 나오는지, 어떤 단서가 어떤 이름과 함께 나오는지, 어떤 낱말이 맞춰 볼 만큼 드문지를 세요.

## 핵심 용어

- **Classification**: 글 전체에 billing이나 tech 같은 라벨 하나를 붙이는 일입니다.
- **Entity tagging**: 낱말마다 사람, 장소, 해당 없음 같은 태그를 붙이는 일입니다.
- **TF-IDF**: 한 문서에서 자주 나오지만 전체 문서에서는 드문 낱말일수록 높은 낱말 가중치입니다.
- **Cosine similarity**: 두 vector가 같은 방향을 얼마나 가리키는지를 나타내며 가중치가 음수가 아니면 0에서 1입니다.
- **Semantic search**: 같은 낱말이 아니라 뜻으로 문서를 찾는 일이며 보통 embedding을 씁니다.

## 문제

메시지는 사람이 읽는 속도보다 빨리 들어옵니다. 어떤 목록에도 없는 새 도시나 고객 이름이 나오고 고객은 도움말 페이지에 없는 말로 환불을 요청합니다. 각 경우를 처리하는 가장 작은 도구는 무엇일까요?

## 개념

세 작업 모두 글을 세기로 바꾸고 그 세기를 비교합니다. 라벨 하나가 이기거나 태그 하나가 이기거나 문서 하나가 가장 높은 점수를 받습니다.

[![질의에 낱말을 더하면 검색 결과 순서가 바뀌는 영상](../assets/clip.gif)](../assets/clip.mp4)

*낱말을 더할 때마다 가장 잘 맞는 문서가 바뀝니다.*

![naive Bayes 모델 하나가 글에 라벨을 붙이고 token에 태그를 붙인다](../assets/diagram-one-model.gif)

*같은 모델이 글에 라벨을 붙이거나 token에 태그를 붙입니다.*

![TF-IDF 가중치, cosine 점수, 정렬된 목록](../assets/diagram-tfidf-search.gif)

*검색은 질의를 순위 목록으로 바꿉니다.*

![정답 라벨의 확률과 idf 가중치](../assets/fig-probability-and-idf.gif)

*파란색은 billing이고 주황색은 tech이며 드문 낱말이 더 무겁습니다.*

<details><summary>The math (optional)</summary>

naive Bayes는 `log P(label) + Σ log P(word | label)`이 가장 큰 라벨을 고릅니다. 어떤 낱말도 확률이 0이 되지 않도록 모든 세기에 1을 더합니다. "refund my card"의 billing 확률은 0.98이고 시험 티켓 6개 중 6개가 맞습니다.

가중치는 `idf = ln((1 + N) / (1 + df)) + 1`입니다. 문서가 6개일 때 `refund`의 가중치는 2.25이고 `the`는 1.34입니다. cosine은 내적을 두 길이의 곱으로 나눈 값입니다.

</details>

## 만들기

같은 세기 모델이 글에 라벨을 붙이고 두 단서로 token에 태그를 붙입니다. 두 단서는 대문자로 시작하는지와 바로 앞 낱말입니다.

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

## 실제 도구로 보기

scikit-learn의 `TfidfVectorizer`가 같은 vector를 만들고 spaCy는 학습된 tagger를 제공합니다. 뜻으로 찾으려면 sentence-transformers가 질의와 문서를 embedding으로 바꿔서 같은 낱말이 없는 바꿔 말하기도 찾아냅니다.

Sources: [scikit-learn text features](https://scikit-learn.org/stable/modules/feature_extraction.html),
[spaCy linguistic features](https://spacy.io/usage/linguistic-features),
[Sentence-BERT](https://arxiv.org/abs/1908.10084),
[semantic search guide](https://www.sbert.net/examples/applications/semantic-search/README.html).

## 결과물

`outputs/skill-text-task-picker.md`는 새 글 문제에서 라벨과 태그와 검색 중 무엇을 고를지 돕습니다.

## 연습 문제

1. "get my money back"를 검색하고 모든 점수가 왜 0인지 말하세요.
2. "Omar visited Cairo"에 태그를 붙이고 모델이 무엇을 틀렸고 왜 그런지 말하세요.
3. `BILL`에 billing 티켓 세 개를 더하고 가장 약한 시험 티켓이 나아지는지 보세요.
