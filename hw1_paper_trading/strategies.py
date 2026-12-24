"""Published ideas that came after the Turtles, each changing one thing.

HISTORY.md tells the story. To use one for your own account, set STRATEGY in
config.py and in AGENTS.md. Every strategy returns {ticker: (shares, reason)}
and only looks at prices up to day i.
"""
import math
import statistics

import config
import rules


def _most(bars, i, account, t, part=1.0):
    value = account.value({x: bars.close[x][i] for x in config.TICKERS})
    return math.floor(part * config.MAX_WEIGHT * value / bars.close[t][i])


def _day_of_month(bars, i):
    k = 0
    while i - k > 0 and bars.dates[i - k - 1][:7] == bars.dates[i][:7]:
        k += 1
    return k


def _swings(bars, i, t, days=20):
    """How much the price has swung lately, as a yearly figure."""
    c = bars.close[t][i - days:i + 1]
    return statistics.pstdev(math.log(b / a) for a, b in zip(c, c[1:])) * math.sqrt(252)


def hold(bars, i, account):
    """Buy once, never sell."""
    return {t: (account.shares[t] or _most(bars, i, account, t), "buy and hold")
            for t in config.TICKERS}


def turtle_full(bars, i, account):
    """The Turtle signals, but put the full amount in at the first signal."""
    out = {}
    for t in config.TICKERS:
        have, close = account.shares[t], bars.close[t][i]
        if i < config.ENTRY_DAYS:
            out[t] = have, "not enough price history yet"
        elif have:
            low = min(bars.low[t][i - config.EXIT_DAYS:i])
            out[t] = (0, "below the exit low: sell all") if close < low else (have, "holding")
        else:
            high = max(bars.high[t][i - config.ENTRY_DAYS:i])
            out[t] = (_most(bars, i, account, t), "above the entry high: buy the full amount") \
                if close > high else (0, "no signal: wait")
    return out


def _average(bars, i, account, monthly, by_swings):
    out, n = {}, config.AVERAGE_DAYS
    waiting = monthly and account.decisions and _day_of_month(bars, i) != config.CHECK_DAY
    for t in config.TICKERS:
        have, close = account.shares[t], bars.close[t][i]
        if i < n:
            out[t] = have, "not enough price history yet"
            continue
        if waiting:
            out[t] = have, "not the monthly check day: no change"
            continue
        average = sum(bars.close[t][i - n + 1:i + 1]) / n
        if close <= average:
            out[t] = 0, f"close {close:.2f} is not above its {n}-day average {average:.2f}: hold none"
            continue
        reason = f"close {close:.2f} is above its {n}-day average {average:.2f}"
        if by_swings:
            swings = _swings(bars, i, t)
            part = min(1.0, config.TARGET_VOL / swings) if swings else 1.0
            out[t] = _most(bars, i, account, t, part), f"{reason}; swings {swings:.0%} a year: {part:.0%} of the full amount"
        else:
            out[t] = have or _most(bars, i, account, t), f"{reason}: hold"
    return out


def average_daily(bars, i, account):
    """Hold while the price is above its 200-day average. Check every day."""
    return _average(bars, i, account, monthly=False, by_swings=False)


def average_monthly(bars, i, account):
    """The same rule, checked once a month (Faber, 2007)."""
    return _average(bars, i, account, monthly=True, by_swings=False)


def average_sized(bars, i, account):
    """The monthly rule, holding less when prices swing a lot (Moreira and Muir, 2017)."""
    return _average(bars, i, account, monthly=True, by_swings=True)


ALL = {
    "hold": hold,
    "turtle": rules.explain,
    "turtle_full": turtle_full,
    "average_daily": average_daily,
    "average_monthly": average_monthly,
    "average_sized": average_sized,
}


def explain(bars, i, account):
    if config.STRATEGY not in ALL:
        raise SystemExit(f"STRATEGY must be one of: {', '.join(ALL)}")
    return ALL[config.STRATEGY](bars, i, account)


def agent(name=None):
    """A decide function for market.simulate."""
    f = ALL[name or config.STRATEGY]
    return lambda bars, i, account: {t: n for t, (n, _) in f(bars, i, account).items()}
