# Homework 1: Break in your AI

> **After a few weeks together, would you sign for it?**

New shoes need to be broken in. So does an AI. You and an AI will run a paper
trading account. The market decides how it went, so nobody can argue with it.
No real money, no brokerage account, and no investment advice.

## Start (Python 3.9 or newer)

    pip install yfinance pytest
    python -m pytest
    python get_prices.py

Then open this folder with your AI and say: "Read AGENTS.md and do the daily
job."

## Every trading day

Follow the agent or overrule it, then hand in the new file from `decisions/`
before 9:30 New York time. No file means no trade that day, and that is allowed.

    python decide.py              follow it
    python decide.py SPY=30       hold 30 shares of SPY, follow it for the rest

## Every week

Run `python settle.py`. Then change **one** thing in `AGENTS.md` and fill in one
row of its change log. That one change is the thinking part. The rest can be the
AI's work.

## At the end

Hand in `AGENTS.md` and a filled-in [`SIGN_OFF.md`](../SIGN_OFF.md). You are not
graded on profit. A few weeks of it are mostly luck.

## If you want more

- [`HISTORY.md`](HISTORY.md): better rules than the ones you start with, and how
  much of the improvement is real
- `python failing.py`: why it is hard to tell a dead strategy from an unlucky one
- `python practice.py`: the agent on old prices. First run `pip install arch` and
  `python get_prices.py --practice`. These are index prices from 1999 to 2018
  without dividends. Before about 2006, most S&P 500 opening prices in this data
  are just the previous close, so early results look a little too good.
- If your AI cannot run programs, paste `AGENTS.md` and the output of
  `python decide.py --look` into the chat.
