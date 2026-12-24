"""Train the agent, evaluate it, and save results.json."""
import json
import math

import config
from agent import QAgent, epsilon_at
from market import STRATEGIES, Market


def run_episode(agent, market, learn):
    state, done, score, actions = market.reset(), False, 0.0, []
    while not done:
        action = agent.act(state)
        next_state, reward, done = market.step(action)
        if learn:
            agent.update(state, action, reward, next_state, done)
        score += reward
        actions.append(action)
        state = next_state
    return score, actions


def train(seed, verbose=False):
    market = Market(seed=seed)
    agent = QAgent(market.n_states, market.n_actions,
                   config.LEARNING_RATE, config.GAMMA, seed=seed + 1)
    recent = []
    for ep in range(config.EPISODES):
        agent.epsilon = epsilon_at(ep, config.EPISODES,
                                   config.EPS_START, config.EPS_END)
        score, _ = run_episode(agent, market, learn=True)
        recent.append(score)
        if verbose and (ep + 1) % 1000 == 0:
            print(f"episode {ep + 1:5d}   mean score {sum(recent) / len(recent):8.1f}")
            recent = []
    if any(math.isnan(v) for row in agent.q for v in row):
        raise RuntimeError("training failed: Q-values are NaN")
    return agent


def evaluate(agent, seed):
    market = Market(seed=seed + 2)
    scores, days, counts = [], [], [0] * len(STRATEGIES)
    for _ in range(config.EVAL_EPISODES):
        score, actions = run_episode(agent, market, learn=False)
        scores.append(score)
        days.append(len(actions))
        for a in actions:
            counts[a] += 1
    total = sum(counts)
    return {
        "student_id": config.STUDENT_ID,
        "mean_score": round(sum(scores) / len(scores), 1),
        "mean_days_traded": round(sum(days) / len(days), 1),
        "horizon": config.HORIZON,
        "strategy_mix": {s: round(c / total, 3) for s, c in zip(STRATEGIES, counts)},
    }


if __name__ == "__main__":
    trained = train(config.STUDENT_ID, verbose=True)
    results = evaluate(trained, config.STUDENT_ID)
    with open("results.json", "w") as f:
        json.dump(results, f, indent=2)
    print(json.dumps(results, indent=2))
