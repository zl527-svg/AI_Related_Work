"""Extra checks (not part of the assignment): test_part2 alone cannot tell a
safe agent from one that earns more by risking bankruptcy."""
import math

import config
from market import BUST_PROB, STRATEGIES, Market
from run import evaluate, train


def test_agent_never_risks_going_bust():
    agent = train(config.STUDENT_ID)
    for state in range(Market.n_states):
        choice = STRATEGIES[agent.act(state)]
        assert BUST_PROB[choice] == 0.0, f"state {state}: chose {choice}"
    results = evaluate(agent, config.STUDENT_ID)
    assert results["mean_days_traded"] == config.HORIZON


def test_repeated_busts_do_not_give_nan():
    from agent import QAgent
    agent = QAgent(2, 4, lr=0.01, gamma=0.95)
    for _ in range(3):
        agent.update(0, 2, -math.inf, 0, True)
    assert agent.q[0][2] == -math.inf
