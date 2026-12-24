"""The demo agent: a simplified version of the published Turtle rules.

AGENTS.md describes these rules in words. Buy only, never borrow, and check
prices once a day after the close.
"""
import math

import config


def explain(bars, i, account):
    """Returns {ticker: (target shares, reason)} using prices up to day i."""
    value = account.value({t: bars.close[t][i] for t in config.TICKERS})
    out = {}
    for t in config.TICKERS:
        have, close, n = account.shares[t], bars.close[t][i], bars.n[t][i]
        if n is None or i < max(config.ENTRY_DAYS, config.EXIT_DAYS):
            out[t] = have, "not enough price history yet"
            continue
        top = max(bars.high[t][i - config.ENTRY_DAYS:i])
        bottom = min(bars.low[t][i - config.EXIT_DAYS:i])
        unit = math.floor(config.RISK * value / n)
        most = math.floor(config.MAX_WEIGHT * value / close)

        if have == 0:
            if close > top:
                out[t] = min(unit, most), (f"close {close:.2f} is above the "
                                           f"{config.ENTRY_DAYS}-day high {top:.2f}: buy one unit")
            else:
                out[t] = 0, f"close {close:.2f} is not above the {config.ENTRY_DAYS}-day high {top:.2f}: wait"
            continue

        day, paid = account.buys[t][-1]
        n_then = bars.n[t][day - 1] or n
        stop = paid - config.STOP * n_then
        if close <= stop:
            out[t] = 0, f"close {close:.2f} is at or below the stop {stop:.2f}: sell all"
        elif close < bottom:
            out[t] = 0, f"close {close:.2f} is below the {config.EXIT_DAYS}-day low {bottom:.2f}: sell all"
        elif close >= paid + config.ADD_STEP * n_then and len(account.buys[t]) < config.MAX_UNITS \
                and have < most:
            out[t] = min(have + unit, most), (f"close {close:.2f} is {config.ADD_STEP} N above the "
                                              f"last buy {paid:.2f}: add one unit")
        else:
            out[t] = have, f"holding; stop {stop:.2f}, {config.EXIT_DAYS}-day low {bottom:.2f}"
    return out


def agent(bars, i, account):
    return {t: n for t, (n, _) in explain(bars, i, account).items()}
