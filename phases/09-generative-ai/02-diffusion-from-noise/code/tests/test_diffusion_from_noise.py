# 레슨 09/02 테스트: 한 번에 건너뛰는 노이즈 공식, 진짜 노이즈로 원본 복원, 이상적 디노이저로 노이즈에서 두 점으로 가는 역과정
import importlib.util
import pathlib

import numpy as np

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_diffusion", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def test_the_signal_fades_as_the_step_grows_and_ends_mostly_noise():
    ab = m.ALPHA_BARS
    assert np.all(np.diff(ab) < 0)
    assert ab[0] > 0.99 and ab[-1] < 0.02


def test_the_jump_formula_has_the_right_mean_and_variance():
    rng = np.random.default_rng(0)
    t = 30
    x = m.q_sample(np.full(200_000, 2.0), t, rng.normal(size=200_000))
    assert abs(x.mean() - 2 * np.sqrt(m.ALPHA_BARS[t])) < 0.01
    assert abs(x.var() - (1 - m.ALPHA_BARS[t])) < 0.01


def test_the_jump_matches_adding_noise_one_small_step_at_a_time():
    rng = np.random.default_rng(1)
    x, t = np.full(200_000, 2.0), 30
    for s in range(t + 1):
        x = np.sqrt(1 - m.BETAS[s]) * x + np.sqrt(m.BETAS[s]) * rng.normal(size=x.shape)
    jump = m.q_sample(np.full(200_000, 2.0), t, rng.normal(size=200_000))
    assert abs(x.mean() - jump.mean()) < 0.02 and abs(x.var() - jump.var()) < 0.02


def test_the_original_is_recovered_exactly_from_the_true_noise():
    rng = np.random.default_rng(2)
    x0, eps = m.make_data(50, 3), rng.normal(size=50)
    for t in (0, 20, 59):
        assert np.allclose(m.x0_from_eps(m.q_sample(x0, t, eps), t, eps), x0)


def test_the_ideal_denoiser_returns_the_true_noise_when_little_noise_was_added():
    rng = np.random.default_rng(4)
    x0, eps = m.make_data(100, 5), rng.normal(size=100)
    assert np.allclose(m.oracle_eps(m.q_sample(x0, 3, eps), 3), eps, atol=1e-6)


def test_reverse_sampling_turns_pure_noise_into_the_two_data_points():
    path = m.sample(4000, seed=0)
    start, end = path[0], path[-1]
    assert path.shape == (m.T + 1, 4000)
    assert abs(start.std() - 1.0) < 0.05 and np.abs(start).mean() < 1.0
    assert 1.8 < np.abs(end).mean() < 2.2 and np.abs(end).std() < 0.35
    assert 0.45 < (end > 0).mean() < 0.55


def test_sampling_is_repeatable_with_a_seed():
    assert np.array_equal(m.sample(10, seed=7), m.sample(10, seed=7))
    assert not np.array_equal(m.sample(10, seed=7), m.sample(10, seed=8))
