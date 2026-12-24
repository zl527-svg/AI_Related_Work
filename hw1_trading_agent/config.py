"""Settings for the trading agent."""

STUDENT_ID = 0            # <- put your student ID number here

# Market
HORIZON = 250             # trading days per episode
BUST_REWARD = 0.0         # reward on the day the fund goes bust

# Training
EPISODES = 6000
LEARNING_RATE = 1.0
GAMMA = 0.95
EPS_START = 1.0
EPS_END = 1.0

# Evaluation
EVAL_EPISODES = 200
