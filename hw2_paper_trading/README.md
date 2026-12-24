# Homework 2: Break in your AI

New running shoes need to be broken in. So does an AI. For the next weeks you
will run a paper trading account together with one, and improve how you work
with it. You may use any AI for any part of this.

No real money is involved, and you do not need a brokerage account. This is a
class exercise, not investment advice.

## Start

You need Python 3.9 or newer.

    pip install yfinance pytest
    python -m pytest              everything should pass
    python get_prices.py          download recent prices
    python decide.py --look       see what the demo agent would do

Then open this folder with your AI and tell it: "Read AGENTS.md and do the daily
job." If your AI cannot run programs, paste `AGENTS.md` and the output of
`python decide.py --look` into the chat.

## Every trading day

Save a decision after the close and hand in the file from `decisions/` before
the market opens at 9:30 New York time. The time your course site receives it is
the time that counts. Hand in nothing and your account does not trade that day.

You can follow the agent or overrule it:

    python decide.py              follow it
    python decide.py SPY=30       hold 30 shares of SPY, follow it for the rest

## Every week

1. Run `python settle.py`. It compares you with the agent left alone and with
   someone who bought once and did nothing.
2. Fill in one row of the change log in `AGENTS.md`.

## At the end

What did you add that the agent left alone did not have? It does not have to be
money.

## Practice on old prices

    pip install arch
    python get_prices.py --practice
    python practice.py 2008-01-01 2009-12-31

This uses the S&P 500 and Nasdaq indexes from 1999 to 2018 in place of SPY and
QQQ. Dividends are not included. Before about 2006, most S&P 500 opening prices
in this data are just the previous close, so early results look a little too good.

## Files

| File | What it is |
|---|---|
| `AGENTS.md` | Instructions for your AI. This is the file you improve. |
| `config.py` | The numbers behind the rules |
| `rules.py` | The demo agent you start with |
| `HISTORY.md`, `strategies.py`, `history.py` | Later strategies, what each one fixed, and how to test that |
| `failing.py` | Why it is hard to tell a dead strategy from an unlucky one |
| `market.py` | Prices, the account, and how orders are filled |
| `decide.py`, `settle.py`, `practice.py` | The programs you run |
| `tests/` | Checks that all of this still works after you change it |
