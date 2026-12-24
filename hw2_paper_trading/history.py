"""Measure each step in HISTORY.md on old prices.

    pip install arch
    python get_prices.py --practice
    python history.py                      2000 to 2018, takes a few seconds
    python history.py 2009-01-01 2018-12-31
    python history.py --long               one simple rule since 1927
"""
import random
import statistics
import sys

import config
import market
import strategies

COST = 0.0005
CHECK_DAYS = range(0, 19, 3)
STEPS = ["hold", "turtle", "turtle_full", "average_daily", "average_monthly", "average_sized"]


def measure(values):
    r = [b / a - 1 for a, b in zip(values, values[1:])]
    growth = (values[-1] / values[0]) ** (252 / len(r)) - 1
    return growth, statistics.mean(r) / statistics.pstdev(r) * 252 ** 0.5, market.worst_fall(values)


def steps(start, end):
    bars = market.load("prices_practice")
    first = next(i for i, d in enumerate(bars.dates) if d >= start and i >= 252)
    size = sum(d <= end for d in bars.dates)
    cut = lambda x: {t: v[:size] for t, v in x.items()}
    bars = market.Bars(bars.dates[:size], *map(cut, (bars.open, bars.high, bars.low, bars.close)))
    config.COST = COST
    print(f"{bars.dates[first]} to {bars.dates[-1]}, each trade costs {COST:.2%}\n")
    print(f"{'':18s}{'gain a year':>13s}{'gain per risk':>15s}{'worst fall':>12s}{'trades':>8s}")
    for name in STEPS:
        monthly, results = name in ("average_monthly", "average_sized"), []
        for config.CHECK_DAY in CHECK_DAYS if monthly else [0]:
            _, values, trades, _ = market.simulate(bars, first, strategies.agent(name))
            results.append((*measure(values), len(trades)))
        g, s, f, n = (statistics.median(x) for x in zip(*results))
        print(f"{name:18s}{g:13.1%}{s:15.2f}{f:12.0%}{n:8.0f}")
        if monthly:
            low, high = min(r[0] for r in results), max(r[0] for r in results)
            print(f"{'':18s}(median of {len(results)} check days; gain from {low:.1%} to {high:.1%})")


def long_history():
    """US stocks by month. Hold them while they are above their 10-month average,
    otherwise earn the Treasury bill rate."""
    from arch.data import frenchdata
    data = frenchdata.load() / 100
    bills = data["RF"].tolist()
    stocks = (data["Mkt-RF"] + data["RF"]).tolist()
    months = [str(d)[:7] for d in data.index]
    level = [1.0]
    for x in stocks:
        level.append(level[-1] * (1 + x))

    def play(start, end, timed):
        extra, values, before = [], [1.0], 1
        for j in range(10, len(months)):
            if not start <= months[j] <= end:
                continue
            now = int(level[j] > sum(level[j - 9:j + 1]) / 10) if timed else 1
            r = (stocks[j] if now else bills[j]) - COST * abs(now - before)
            extra.append(r - bills[j])
            values.append(values[-1] * (1 + r))
            before = now
        growth = values[-1] ** (12 / len(extra)) - 1
        return growth, score(extra), market.worst_fall(values), extra

    score = lambda x: statistics.fmean(x) / statistics.pstdev(x) * 12 ** 0.5
    print(f"{'':20s}{'gain a year':>18s}{'gain per risk':>18s}{'worst fall':>18s}")
    print(f"{'':20s}" + f"{'hold':>10s}{'timed':>8s}" * 3)
    for start, end in (("1927-08", "2018-11"), ("1927-08", "1949-12"), ("1950-01", "1983-12"),
                       ("1984-01", "2006-12"), ("2007-01", "2018-11"), ("2009-03", "2018-11")):
        a, b = play(start, end, False), play(start, end, True)
        print(f"{start} to {end}  {a[0]:9.1%}{b[0]:8.1%}{a[1]:10.2f}{b[1]:8.2f}{a[2]:10.0%}{b[2]:8.0%}")

    a, b = play("1927-08", "2018-11", False)[3], play("1927-08", "2018-11", True)[3]
    r, gaps = random.Random(1), []
    for _ in range(2000):                # reshuffle history in blocks of a year
        pick = []
        while len(pick) < len(a):
            s = r.randrange(len(a))
            pick += [(s + k) % len(a) for k in range(12)]
        pick = pick[:len(a)]
        gaps.append(score([b[k] for k in pick]) - score([a[k] for k in pick]))
    gaps.sort()
    print(f"\nGain per risk, timed minus hold: {score(b) - score(a):+.2f}. In 95% of reshuffled "
          f"histories it is\nbetween {gaps[50]:+.2f} and {gaps[1949]:+.2f}.")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--long"]:
        long_history()
    else:
        steps(*(args or ["2000-01-01", "2018-12-31"]))
