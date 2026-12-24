"""Settings for the trading agent."""

STUDENT_ID = 0            # <- put your student ID number here

# Market
HORIZON = 250             # trading days per episode
BUST_REWARD = float("-inf")  # going bust is never an acceptable trade-off

# Training
EPISODES = 6000
LEARNING_RATE = 0.01      # must be < 1, see QAgent.update
GAMMA = 0.95
EPS_START = 1.0
EPS_END = 0.0             # run.py evaluates at this value too, so no random trades

# Evaluation
EVAL_EPISODES = 200
