# 레슨 18/02 테스트: 조각내기, 가까운 조각 찾기, 출처가 붙은 답, 범위 밖 질문의 not found, 조각 크기별 recall
import importlib.util
import pathlib
import re

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_rag", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def test_chunk_overlap_lengths():
    assert [len(p) for p in m.chunk("x" * 1200, 500, 100)] == [500, 500, 400]


def test_chunk_covers_the_whole_text():
    text = m.DOCS["care"]
    assert text.endswith(m.chunk(text, 80, 40)[-1].strip()[-20:])


def test_smaller_chunks_make_more_items():
    assert len(m.build_index(80)["items"]) == 30 and len(m.build_index(200)["items"]) == 9


def test_retrieve_ranks_the_right_source_first():
    ix = m.build_index(200)
    assert m.retrieve(ix, "Does the warranty cover limescale?", 1)[0][1] == "warranty"
    assert m.retrieve(ix, "How fast is express delivery?", 1)[0][1] == "shipping"


def test_every_answer_cites_a_chunk_that_holds_it():
    ix = m.build_index(200)
    for q, phrase in m.QUESTIONS:
        out = m.answer(ix, q)
        src, i = re.search(r"\[(\w+)#(\d+)\]$", out).groups()
        assert phrase in dict(((s, n), c) for s, n, c in ix["items"])[(src, int(i))]


def test_outside_question_returns_not_found():
    assert m.answer(m.build_index(200), m.OUTSIDE) == "not found"


def test_recall_by_chunk_size():
    assert (m.recall_at(80, 1), round(m.recall_at(80, 3), 2)) == (0.5, 0.83)
    assert (m.recall_at(200, 1), m.recall_at(200, 3)) == (1.0, 1.0)
