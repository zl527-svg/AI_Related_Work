"""Tabular Q-learning agent. Fill in the four TODOs."""
import random


class QAgent:
    def __init__(self, n_states, n_actions, lr, gamma, seed=0):
        self.n_actions = n_actions
        self.lr = lr
        self.gamma = gamma
        self.epsilon = 1.0
        self.rng = random.Random(seed)
        self.q = [[0.0] * n_actions for _ in range(n_states)]

    def act(self, state):
        """TODO 1. Epsilon-greedy action selection.

        With probability self.epsilon return a random action, otherwise the
        action with the highest Q-value in this state (lowest index on ties).
        Use self.rng for randomness.
        """
        raise NotImplementedError

    def td_target(self, reward, next_state, done):
        """TODO 2. One-step Q-learning target.

        There is no future value after the episode has ended.
        """
        raise NotImplementedError

    def update(self, state, action, reward, next_state, done):
        """TODO 3. Move Q(state, action) toward the target by a step of self.lr."""
        raise NotImplementedError


def epsilon_at(episode, n_episodes, start, end):
    """TODO 4. Linear exploration schedule.

    Go from `start` at episode 0 to `end` halfway through training, then
    stay at `end`.
    """
    raise NotImplementedError
