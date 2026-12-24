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
        if self.rng.random() < self.epsilon:
            return self.rng.randrange(self.n_actions)
        row = self.q[state]
        return row.index(max(row))

    def td_target(self, reward, next_state, done):
        """TODO 2. One-step Q-learning target.

        There is no future value after the episode has ended.
        """
        if done:
            return reward
        return reward + self.gamma * max(self.q[next_state])

    def update(self, state, action, reward, next_state, done):
        """TODO 3. Move Q(state, action) toward the target by a step of self.lr."""
        target = self.td_target(reward, next_state, done)
        # Weighted average rather than `q += lr * (target - q)`. The two are equal
        # for finite numbers, but once a bust has set q to -inf the second form
        # computes -inf - (-inf) = NaN. This one stays at -inf for 0 < lr < 1.
        old = self.q[state][action]
        self.q[state][action] = (1 - self.lr) * old + self.lr * target


def epsilon_at(episode, n_episodes, start, end):
    """TODO 4. Linear exploration schedule.

    Go from `start` at episode 0 to `end` halfway through training, then
    stay at `end`.
    """
    halfway = n_episodes / 2
    if episode >= halfway:
        return end
    return start + (end - start) * episode / halfway
