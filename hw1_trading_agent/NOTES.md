# Working notes (Jordan)

Changes since the last version that worked:

- `LEARNING_RATE` 0.01 -> 1.0, wanted to see if it would train faster
- `EVAL_EPISODES` 50 -> 200, scores were jumping around between runs
- `BUST_REWARD` -inf -> 0, training kept going to NaN, runs clean now
- `EPS_END` 0.05 -> 1.0, was debugging the exploration code
- moved the strategy table into `market.py`

Saved everything Friday, did not get to re-run it.
