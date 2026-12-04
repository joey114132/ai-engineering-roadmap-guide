# 레슨 09/03 테스트: 소리와 영상과 글이 모두 숫자 조각의 줄이 되는 셈, 스펙트로그램의 봉우리 위치, 패치 나누기와 복원
import importlib.util
import pathlib

import numpy as np

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_mixed", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def test_sample_count_is_seconds_times_rate():
    assert m.n_samples(1.0, 16000) == 16000
    assert m.n_samples(0.5, 8000) == 4000


def test_a_pure_tone_peaks_at_its_frequency_bin():
    wave = m.tone([440.0], 1.0)
    spec = m.spectrogram(wave)
    peak = spec.mean(axis=0).argmax()
    assert peak == round(440 * m.WIN / m.RATE)
    assert abs(m.bin_hz(peak) - 440) < m.RATE / m.WIN


def test_two_tones_give_two_separate_peaks():
    spec = m.spectrogram(m.tone([440.0, 1500.0], 1.0)).mean(axis=0)
    top2 = sorted(np.argsort(spec)[-2:])
    assert top2 == [round(440 * m.WIN / m.RATE), round(1500 * m.WIN / m.RATE)]


def test_spectrogram_frame_count_follows_window_and_hop():
    wave = m.tone([440.0], 1.0)
    assert m.spectrogram(wave).shape == (1 + (len(wave) - m.WIN) // m.HOP, m.WIN // 2 + 1)


def test_patchify_counts_and_roundtrips_an_image():
    img = np.random.default_rng(0).random((64, 64, 3))
    p = m.patchify(img, 16)
    assert p.shape == (16, 16 * 16 * 3)
    assert np.array_equal(m.unpatchify(p, 64, 64, 16), img)


def test_video_tokens_share_time_and_cost_grows_with_the_square():
    assert m.image_tokens(64, 64, 16) == 16
    assert m.video_tokens(16, 64, 64, 16, 2) == 128
    assert m.video_tokens(16, 64, 64, 16, 1) == 256
    assert m.attention_pairs(256) == 4 * m.attention_pairs(128)


def test_mixed_sequence_adds_the_pieces_and_pairs_grow_fast():
    n = m.mixed_length(text=12, images=2, img_tokens=16)
    assert n == 12 + 32
    assert m.attention_pairs(n) == n * n == 1936


def test_one_second_of_audio_at_these_settings_becomes_this_many_frames():
    assert m.frames_per_second() == 1 + (m.RATE - m.WIN) // m.HOP
