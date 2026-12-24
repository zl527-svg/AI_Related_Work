# Warm-up: What should you tell the agent?

Optional, for one class.

A campus cafe uses an agent to decide how many pastries to order each morning.
The agent already works. It learned by reinforcement learning, and with the
right numbers its plan is close to the best possible one.

It still needs things from you. It cannot decide how much waste bothers you. It
plans for exactly the week you describe. Your job is to decide what to tell it,
and whether you accept what it does with that.

You may use any AI for any part of this.

## Before class (70 points)

You need Python 3.9 or newer and nothing else.

1. Open `my_inputs.py` and set your student ID and the two costs.
2. Run `python run.py`. It takes a few seconds and writes `results.json`.
3. Change one number, run it again, and see what the agent does differently.

If `run.py` runs and you hand in `results.json`, you get all 70 points.

## In class (10 points)

Your teacher will tell you what is happening on campus in the next four weeks.
You then have five minutes to set `BUSY` and hand in `my_inputs.py`. After that
you cannot change it.

Your teacher then gives the real numbers, and everyone runs the same four weeks:

    python live.py <week 1> <week 2> <week 3> <week 4>

Points are by profit: top third 10, middle third 8, bottom third 6.

## After class (20 points)

Answer in `ANSWERS.md`. A few sentences each, in any language. Grammar is not
graded.

1. What did you tell the agent, and why those numbers?
2. Which number changed its plan the most when you changed it?
3. The agent did its job with what you gave it. Do you accept the result? What
   would you tell it differently next time?

## Files

| File | What it is |
|---|---|
| `my_inputs.py` | The only file you edit |
| `cafe.py` | The cafe and the learning agent |
| `run.py` | Trains the agent and shows its plan |
| `live.py` | The four live weeks |
