# 레슨 06/03 테스트: 단순 RNN 은 신호를 잃고 게이트 셀은 간직하며 attention 은 거리와 상관없이 직접 본다
import importlib.util
import pathlib

import numpy as np

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_memory", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)


def test_a_pulse_leaves_a_trace_right_after_it_arrives_in_both_cells():
    assert m.remembered(m.rnn_run, 1) > 0.5 and m.remembered(m.lstm_run, 1) > 0.5


def test_plain_rnn_forgets_the_pulse_within_a_dozen_steps():
    assert m.remembered(m.rnn_run, 12) < 1e-3


def test_gated_cell_still_remembers_the_pulse_after_twenty_four_steps():
    assert m.remembered(m.lstm_run, 24) > 0.2


def test_memory_of_the_rnn_shrinks_by_more_than_half_each_step():
    r = [m.remembered(m.rnn_run, t) for t in range(2, 8)]
    assert all(b < 0.6 * a for a, b in zip(r, r[1:]))


def test_forget_gate_value_sets_how_much_survives():
    keep = [m.remembered(m.lstm_run, 20, bf=m.logit(f)) for f in (0.5, 0.9, 0.99)]
    assert keep[0] < keep[1] < keep[2] and keep[0] < 1e-3


def test_no_pulse_means_nothing_to_remember():
    assert m.rnn_run([0.0] * 10)[-1] == 0.0
    assert m.lstm_run([0.0] * 10)[-1] == 0.0


def test_gates_stay_between_zero_and_one():
    z = np.linspace(-50, 50, 11)
    assert ((m.sigmoid(z) >= 0) & (m.sigmoid(z) <= 1)).all()


def test_attention_weights_sum_to_one_and_find_the_pulse_at_any_distance():
    for T in (20, 60):
        w = m.attend_weights(T)
        assert abs(w.sum() - 1) < 1e-12 and int(np.argmax(w)) == 0
    assert m.attend_weights(20)[0] > 0.9


def test_attention_path_from_the_last_step_to_the_first_is_one_hop():
    assert m.hops("rnn", 20) == 19 and m.hops("attention", 20) == 1
