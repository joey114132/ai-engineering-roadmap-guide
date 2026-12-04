# 레슨 08/01 테스트: 토큰 수, 온도와 확률, 다음 토큰 반복, GPT-2 small 파라미터 수
import importlib.util
import math
import pathlib
import random

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_how_a_gpt_writes", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def entropy(p):
    return -sum(x * math.log(x) for x in p if x > 0)


def test_gpt2_small_config_gives_124_439_808_parameters():
    assert m.gpt_params() == 124_439_808
    assert m.gpt_params(V=50257, T=1024, d=768, L=12) == sum(m.gpt_parts().values())


def test_token_table_is_the_biggest_single_table_and_mlps_the_biggest_part_over_all_blocks():
    parts = m.gpt_parts()
    assert max(parts, key=parts.get) == "MLP"
    assert parts["token table"] == 50257 * 768 == 38_597_376
    assert parts["token table"] > parts["position table"] > 0
    assert parts["token table"] > parts["attention"] / 12


def test_same_text_costs_a_different_number_of_tokens_under_two_vocabularies():
    assert len(m.tokenize("the cat sat", m.CHARS)) == 11
    assert m.tokenize("the cat sat", m.WORD_PIECES) == ["the", "▁cat", "▁sat"]


def test_tokenizer_round_trips_the_text():
    for text in ("the dog sat on the log .", "the cat saw the mat ."):
        for pieces in (m.CHARS, m.WORD_PIECES):
            assert "".join(m.tokenize(text, pieces)).replace("▁", " ") == text


def test_softmax_sums_to_one_and_lesson_numbers_hold_after_the():
    p = m.softmax(m.next_logits("the"))
    assert math.isclose(sum(p), 1.0)
    by = dict(zip(m.VOCAB, p))
    assert math.isclose(by["cat"], 1 / 3) and math.isclose(by["mat"], 1 / 6)
    sharp = dict(zip(m.VOCAB, m.softmax(m.next_logits("the"), 0.5)))
    assert math.isclose(sharp["cat"], 0.4) and math.isclose(sharp["log"], 0.1)


def test_low_temperature_sharpens_and_high_temperature_flattens():
    z = m.next_logits("the")
    low, mid, high = (entropy(m.softmax(z, t)) for t in (0.2, 1.0, 3.0))
    assert low < mid < high


def test_sampling_frequencies_match_the_probabilities():
    p = m.softmax(m.next_logits("the"))
    rng = random.Random(1)
    draws = rng.choices(m.VOCAB, p, k=6000)
    for w, q in zip(m.VOCAB, p):
        assert abs(draws.count(w) / 6000 - q) < 0.03


def test_generate_is_repeatable_and_only_writes_pairs_it_has_seen():
    a, steps = m.generate("the", 12, T=1.0, seed=3)
    assert a == m.generate("the", 12, T=1.0, seed=3)[0]
    assert len(a) == 13 and len(steps) == 12
    seen = set(zip(m.WORDS, m.WORDS[1:]))
    assert all(pair in seen for pair in zip(a, a[1:]))
