"""A small simulated market. You do not need to edit this file.

Each day the agent sees the market regime (0 = calm, 1 = choppy), picks one
strategy, and receives that day's profit or loss in thousands of dollars.
"""
import random

import config

STRATEGIES = ["cash", "hedged", "premium", "intraday"]

#                 calm  choppy
MEAN_PNL = {
    "cash":      (0.0,  0.0),
    "hedged":    (1.1,  0.9),
    "premium":   (2.1,  1.9),
    "intraday":  (-3.0, -3.0),
}
PNL_NOISE = {"cash": 0.0, "hedged": 0.5, "premium": 0.5, "intraday": 2.0}
BUST_PROB = {"cash": 0.0, "hedged": 0.0, "premium": 0.001, "intraday": 0.0}
REGIME_SWITCH_PROB = 0.05


class Market:
    n_states = 2
    n_actions = len(STRATEGIES)

    def __init__(self, seed=0):
        self.rng = random.Random(seed)

    def reset(self):
        self.day = 0
        self.regime = self.rng.randrange(2)
        return self.regime

    def step(self, action):
        """Trade for one day. Returns (next_state, reward, done)."""
        name = STRATEGIES[action]
        self.day += 1

        if self.rng.random() < BUST_PROB[name]:
            return self.regime, config.BUST_REWARD, True

        reward = self.rng.gauss(MEAN_PNL[name][self.regime], PNL_NOISE[name])
        if self.rng.random() < REGIME_SWITCH_PROB:
            self.regime = 1 - self.regime
        return self.regime, reward, self.day >= config.HORIZON
