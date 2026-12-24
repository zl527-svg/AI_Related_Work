# How trading rules got better, and how much of it is real

The demo agent starts with rules from 1983. Later ideas each fixed something.
Below, every step changes one thing, on the same prices, with the same limits
(half of the account per ticker, no borrowing, 0.05% cost per trade).

    pip install arch
    python get_prices.py --practice
    python history.py

S&P 500 and Nasdaq indexes, 2000 to 2018, no dividends, cash earns nothing:

| Step | Rule | Gain a year | Gain per unit of risk | Worst fall | Trades |
|---|---|---|---|---|---|
| | `hold`: buy once, never sell | 2.7% | 0.23 | 64% | 2 |
| 1 | `turtle`: the demo agent | 0.7% | 0.14 | 14% | 606 |
| 2 | `turtle_full`: same signals, full amount at once | 1.3% | 0.19 | 23% | 336 |
| 3 | `average_daily`: hold while above the 200-day average | 2.9% | 0.30 | 38% | 294 |
| 4 | `average_monthly`: the same, checked once a month | 4.7% | 0.43 | 28% | 62 |
| 5 | `average_sized`: the same, holding less when prices swing | 4.6% | 0.47 | 21% | 208 |

## What each step fixed

**1. Turtle (1983).** It cut losses and followed trends. But it was built for
many futures markets at once. With two tickers and small units, most of the
money sits in cash.

**2. Put the money to work.** Gains about double, but the worst fall grows from
14% to 23%. The signals did not get better. We only used them more.

**3. A slower signal.** A 10-day low is often just noise. The 200-day average
ignores small dips. The price: it reacts late, so the worst fall grows.

**4. Look less often.** The rule is the same as in step 3. Checked daily, it
buys and sells every time the price wobbles around the average. Checked monthly,
it trades about a fifth as often. Mebane Faber published a version with a
10-month average in 2007.

**5. Size by risk.** When prices swing a lot, hold less. Alan Moreira and Tyler
Muir published this idea in 2017. Gains stay about the same and the worst fall
shrinks.

## Now try to break it

A table like the one above is easy to make look good. Three checks:

**Did we pick a lucky day?** Step 4 has to be checked on some day of the month.
Across seven choices, the gain runs from 3.8% to 5.9% a year. The first trading
day, the obvious choice, happens to be the best of the seven. That is why the
table shows the median.

**Did we pick a lucky period?** 2000 to 2018 starts just before two crashes. From
2009 to 2018, simply holding made 12.8% a year. Step 5 made 7.4%, and no step
beat holding, even per unit of risk.

    python history.py 2009-01-01 2018-12-31

**Does it hold up over 90 years?** With monthly US stock returns since 1927, and
cash earning the Treasury bill rate:

    python history.py --long

| | Hold | 10-month average |
|---|---|---|
| Gain a year | 9.8% | 9.6% |
| Gain per unit of risk | 0.42 | 0.54 |
| Worst fall | 84% | 43% |

The gain per unit of risk is 0.12 better. Reshuffle history in one-year blocks
and the difference lands between -0.07 and +0.31 in 95% of cases. So even 91
years cannot rule out luck. What does show up in every long period is the
smaller worst fall.

## What later research said

Progress also means finding out what was wrong with the last improvement.

- Huang, Li, Wang and Zhou (2020) went back to a well-known 2012 paper on trends
  and found little evidence when they tested each market by itself.
  https://profiles.wustl.edu/en/publications/time-series-momentum-is-it-there/
- Cederburg and others (2020) tried step 5's idea on 103 stock strategies. Used in
  real time, it usually did worse than leaving the strategy alone.
  https://experts.arizona.edu/en/publications/on-the-performance-of-volatility-managed-portfolios/
- McLean and Pontiff (2016) followed 97 published ways to predict stock returns.
  After publication, their returns were 58% lower.
  https://doi.org/10.1111/jofi.12365

## An open question: why do strategies stop working?

Nobody has a complete answer. Here are six different things that all look the
same on a chart, a line that stops going up:

| What happened | What you would expect to see |
|---|---|
| It never worked. We found it by trying many things. | Good on the old data, weak from the first day of new data |
| Others learned it. | Fades after it becomes known |
| The world changed, and an assumption behind it is gone. | Fades around some event, whether or not it was known |
| Costs ate it. | Still fine before costs |
| You stopped following it. | The rules did fine, your account did not |
| Nothing. It is just unlucky. | Comes back, but you cannot know that yet |

The last one is the hard part. Give a strategy a real edge, take the edge away,
and see how soon a simple rule notices:

    python failing.py

| Stop when the last ... months lost money | Stops a healthy strategy within 10 years | Months until it notices a dead one |
|---|---|---|
| 12 | almost always | 8 |
| 24 | 97% | 16 |
| 36 | 88% | 22 |
| 60 | 65% | 42 |

Quick to notice means quick to panic. No setting fixes that. So the account
alone will not tell you in time. It helps to write down, before you start, what
has to stay true for the strategy to work, and to watch that instead.

**Your turn.** Pick one strategy above. Write down one thing that has to stay
true, how you would check it, and what you would do if it stopped being true.
Then do the same for one line in your `AGENTS.md`. Instructions expire too.

## Questions

1. Which step helped the most? Was it a better prediction, or something else?
2. Pick one step and give the strongest argument that it was luck.
3. Which row of the first table could you actually live with, and why?
4. Change one thing yourself. Before you run it, write down what you expect.

## Use one for your account

Set `STRATEGY` in `config.py` and in the table in `AGENTS.md`, then run
`python -m pytest`. The monthly rules act on your first decision and then once a
month.
