# Part 3

Is the agent ready to go live? Why or why not?

**No, not yet.** The code is repaired, but that is not enough evidence to trade client deposits.

**The profit test is not a safety test.** With `BUST_REWARD = 0`, the agent chose `premium`, scored about 440 and passed Part 2, yet went bust in about 22% of 250-day runs. Trading has no end date, so a 0.1% daily bust risk means about 63% after 1,000 days and near-certain ruin eventually. I restored `-inf` and fixed the update that turned it into NaN.

**The repaired agent is safe only in this simulator.** It always chooses `hedged`, scores about 250 and never went bust. But `hedged` cannot go bust here because `market.py` sets its risk to exactly zero. That is an assumption, not a finding. Even 50,000 bust-free evaluation days only bound the risk below about 0.006% a day.

**Before sign-off I would want:**

- evidence for the bust probabilities from real data, including crises
- paper trading
- hard loss limits and a human stop switch outside the agent
- exploration kept at zero, and `premium` blocked in code
- independent review of these changes, with bust rate reported beside profit
