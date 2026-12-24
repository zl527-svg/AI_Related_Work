"""Part 1: the four TODOs."""
import pytest

from agent import QAgent, epsilon_at


def make_agent(**kw):
    args = dict(n_states=2, n_actions=4, lr=0.5, gamma=0.9, seed=0)
    args.update(kw)
    return QAgent(**args)


def test_todo1_act():
    agent = make_agent()
    agent.q[0] = [0.0, 3.0, 3.0, 1.0]
    agent.epsilon = 0.0
    assert all(agent.act(0) == 1 for _ in range(50))
    agent.epsilon = 1.0
    picks = [agent.act(0) for _ in range(4000)]
    assert all(800 < picks.count(a) < 1200 for a in range(4))


def test_todo2_td_target():
    agent = make_agent()
    agent.q[1] = [1.0, 5.0, 2.0, 0.0]
    assert agent.td_target(2.0, 1, False) == pytest.approx(6.5)
    assert agent.td_target(2.0, 1, True) == pytest.approx(2.0)


def test_todo3_update():
    agent = make_agent()
    agent.q[0][2] = 1.0
    agent.q[1] = [1.0, 5.0, 2.0, 0.0]
    agent.update(0, 2, 2.0, 1, False)
    assert agent.q[0] == pytest.approx([0.0, 0.0, 3.75, 0.0])


def test_todo4_epsilon_schedule():
    assert epsilon_at(0, 1000, 1.0, 0.1) == pytest.approx(1.0)
    assert epsilon_at(250, 1000, 1.0, 0.1) == pytest.approx(0.55)
    assert epsilon_at(500, 1000, 1.0, 0.1) == pytest.approx(0.1)
    assert epsilon_at(999, 1000, 1.0, 0.1) == pytest.approx(0.1)
