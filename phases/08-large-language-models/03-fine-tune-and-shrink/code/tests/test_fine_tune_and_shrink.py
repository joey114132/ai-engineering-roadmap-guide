# 레슨 08/03 테스트: LoRA 가 훈련하는 숫자의 수와 랭크, 양자화 오차와 이상치, 메모리 계산
import importlib.util
import pathlib

import numpy as np

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_fine_tune_shrink", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def test_lora_trains_a_tiny_fraction_of_the_numbers():
    assert m.lora_params(4096, 8) == 65_536
    assert 4096 * 4096 == 16_777_216
    assert round(m.lora_params(4096, 8) / 4096**2, 4) == 0.0039


def test_training_starts_from_the_frozen_model_because_b_is_zero():
    W0, W1 = m.make_task()
    _, _, losses = m.lora_fit(W0, W1, r=2)
    X_loss = losses[0]
    assert X_loss > 0.1
    A, B, _ = m.lora_fit(W0, W1, r=2, steps=0)
    assert not B.any() and A.shape == (2, 8)


def test_rank_two_update_is_recovered_with_rank_two_but_not_with_rank_one():
    W0, W1 = m.make_task()
    _, _, l2 = m.lora_fit(W0, W1, r=2)
    _, _, l1 = m.lora_fit(W0, W1, r=1)
    assert l2[-1] < 1e-3 * l2[0]
    assert l1[-1] > 0.05 * l1[0]


def test_the_learned_overlay_matches_the_true_change():
    W0, W1 = m.make_task()
    A, B, _ = m.lora_fit(W0, W1, r=2)
    assert np.abs(W0 + B @ A - W1).max() < 0.05


def test_quantized_weights_sit_on_a_grid_of_at_most_2_to_the_bits_minus_one_levels():
    w = np.random.default_rng(0).normal(size=500)
    for bits in (2, 4, 8):
        assert len(np.unique(m.quantize(w, bits))) <= 2**bits - 1


def test_error_grows_as_bits_shrink_and_the_largest_weight_is_exact():
    w = np.random.default_rng(1).normal(size=500)
    errs = [m.quant_error(w, b) for b in (8, 6, 4, 3, 2)]
    assert errs == sorted(errs)
    q = m.quantize(w, 4)
    assert np.isclose(q[np.argmax(np.abs(w))], w[np.argmax(np.abs(w))])


def test_one_outlier_wrecks_per_tensor_rounding_and_blocks_repair_it():
    plain = m.quant_error(m.with_outlier(size=0.0)[1:], 8)
    w = m.with_outlier()
    whole, blocks = m.quant_error(w[1:], 8), m.quant_error(w, 8, block=64)
    assert m.quant_error(w, 8) > 5 * plain
    assert blocks < 0.5 * m.quant_error(w, 8)
    assert whole < blocks * 3


def test_memory_in_gigabytes_follows_bits_per_weight():
    assert m.model_gb(7e9, 16) == 14.0
    assert m.model_gb(7e9, 8) == 7.0
    assert m.model_gb(7e9, 4) == 3.5
