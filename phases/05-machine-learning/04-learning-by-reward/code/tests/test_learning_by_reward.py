# 레슨 05/04 테스트: 복도 환경의 규칙, Q-learning 이 정책과 가치를 배우는지, 탐험이 꺼지면 배우지 못하는지
import importlib.util
import pathlib

import numpy as np

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_reward", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

_H = m.train()
Q, STEPS = _H[-1][0], [h[1] for h in _H]


def test_the_wall_blocks_and_the_goal_pays_once():
    assert m.step(0, 0) == (0, 0.0, False)
    assert m.step(2, 1) == (3, 0.0, False)
    assert m.step(m.GOAL - 1, 1) == (m.GOAL, 1.0, True)


def test_the_learned_policy_walks_right_from_every_state():
    assert list(np.argmax(Q[: m.GOAL], axis=1)) == [1] * m.GOAL


def test_the_value_of_going_right_shrinks_by_gamma_each_step_from_the_goal():
    right = Q[: m.GOAL, 1]
    assert np.all(np.diff(right) > 0)
    assert abs(right[0] - 0.9 ** (m.GOAL - 1)) < 0.05 and right[-1] > 0.95


def test_episodes_get_shorter_as_the_agent_learns():
    first, last = np.mean(STEPS[:5]), np.mean(STEPS[-20:])
    assert first > 2 * last and m.GOAL <= last < m.GOAL + 2  # 5 is the shortest possible walk


def test_a_random_walk_needs_far_more_steps_than_the_learned_walk():
    assert m.random_walk_steps() > 3 * np.mean(STEPS[-20:])


def test_with_no_learning_rate_nothing_is_learned():
    assert not m.train(alpha=0.0)[-1][0].any()


def test_always_acting_at_random_never_makes_the_walk_shorter():
    steps = [h[1] for h in m.train(eps=1.0)]
    assert np.mean(steps[-20:]) > 15
