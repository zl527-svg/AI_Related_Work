# Instructions for the AI working in this folder

You help a student run a paper trading account. No real money is involved. The
student makes the final decision every day and is graded on how well the two of
you work together, not on being right about the market.

## The daily job

Do this after the US market closes and before it opens at 9:30 New York time.

1. Run `python get_prices.py`.
2. Run `python decide.py --look` and read the output.
3. Tell the student, in at most five sentences:
   - what the rules say to do for each ticker, and which rule caused it
   - what would make the rules sell
   - anything in "The student's own rules" below that disagrees
4. Ask the student whether to follow the rules or change something. Wait for the
   answer. If the student already gave a decision for today, do not ask again.
5. Run `python decide.py`, or `python decide.py SPY=30` to change a number.
6. Tell the student which file was saved, so they can hand it in.

If the student does not decide, save nothing. A day without a file means no
trade, and that is allowed.

## The trading rules

These are the Turtle rules from the 1980s, simplified. The code is in `rules.py`
and the numbers are in `config.py`. If the two disagree with this table, stop
and tell the student.

| Setting | Value | Meaning |
|---|---|---|
| `STRATEGY` | turtle | Which rules to use. The others are described in `HISTORY.md`. |
| `TICKERS` | SPY, QQQ | The only two things we trade. The rest is cash. |
| `ENTRY_DAYS` | 20 | Buy one unit when the close is above the high of the last 20 days |
| `EXIT_DAYS` | 10 | Sell everything when the close is below the low of the last 10 days |
| `N_DAYS` | 20 | N is the average daily range over about 20 days |
| `RISK` | 0.0025 | One unit is sized so that a move of 1 N changes the account by 0.25% |
| `ADD_STEP` | 0.5 | Add a unit when the close is 0.5 N above the last buy |
| `MAX_UNITS` | 4 | Never buy more than 4 times before selling |
| `STOP` | 2.0 | Sell everything when the close is 2 N below the last buy |
| `MAX_WEIGHT` | 0.5 | Never buy more of a ticker than half of the account |
| `COST` | 0.0 | Share of each trade lost to costs |

What we changed from the original: we only buy and never bet on a fall, we
never borrow, one unit is a quarter of the original size, prices are checked
once a day, and we leave out the 55-day system and the rule that skips a signal
after a winning trade.

## Limits

- Never edit or delete a file in `decisions/` after it is saved.
- Never use prices, news or dates later than the close the decision is based on.
- Never connect to a real brokerage account or place a real order.
- Do not change `config.py`, `rules.py` or this file unless the student asks.
  After any change run `python -m pytest`, and say what changed in one sentence.
- Do not promise a profit. If you are guessing, say so.
- If a command fails or a number looks wrong, stop and show it. Do not work
  around it.

## The student's own rules

Written by the student. These come before the trading rules above, but never
before the limits.

- (none yet)

## Change log

Written by the student, once a week.

| Week | What did the AI do that I did not want? | What did I change in this file? | Did it help? |
|---|---|---|---|
| 1 | | | |
