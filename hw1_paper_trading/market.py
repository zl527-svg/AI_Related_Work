"""Prices, the paper account, and the rules for filling orders.

A decision uses prices up to the close of one day and is filled at the open of
the next trading day. No decision means no trade.
"""
import csv
import pathlib
from dataclasses import dataclass, field

import config

HERE = pathlib.Path(__file__).parent


@dataclass
class Bars:
    dates: list
    open: dict
    high: dict
    low: dict
    close: dict
    n: dict = field(default_factory=dict)

    def __post_init__(self):
        for t in self.close:
            self.n[t] = average_range(self.high[t], self.low[t], self.close[t])


def average_range(high, low, close):
    """N: a running average of the true range, using only past days."""
    days, out, n = config.N_DAYS, [], None
    ranges = []
    for i in range(len(close)):
        previous = close[i - 1] if i else close[i]
        r = max(high[i], previous) - min(low[i], previous)
        ranges.append(r)
        if i + 1 == days:
            n = sum(ranges) / days
        elif i + 1 > days:
            n = (n * (days - 1) + r) / days
        out.append(n)
    return out


def load(folder="prices", tickers=None):
    """Read <ticker>.csv files with Date, Open, High, Low, Close."""
    tables = {}
    for t in tickers or config.TICKERS:
        path = HERE / folder / f"{t}.csv"
        if not path.exists():
            raise SystemExit(f"{path} is missing. Run get_prices.py first.")
        with open(path, newline="") as f:
            tables[t] = {r["Date"]: r for r in csv.DictReader(f)}
    dates = sorted(set.intersection(*(set(x) for x in tables.values())))
    column = lambda name: {t: [float(x[d][name]) for d in dates] for t, x in tables.items()}
    return Bars(dates, column("Open"), column("High"), column("Low"), column("Close"))


@dataclass
class Account:
    cash: float
    shares: dict
    buys: dict      # per ticker: (day index, price) of each buy since it was last empty
    decisions: int = 0

    def value(self, prices):
        return self.cash + sum(n * prices[t] for t, n in self.shares.items())


def new_account():
    return Account(float(config.START_CASH), {t: 0 for t in config.TICKERS},
                   {t: [] for t in config.TICKERS})


def problems(target, account, prices):
    """Why a decision may not be used. An empty list means it is fine."""
    out = []
    value = account.value(prices)
    for t, n in target.items():
        if t not in config.TICKERS:
            out.append(f"{t} is not on the list")
        elif isinstance(n, bool) or not isinstance(n, int) or n < 0:
            out.append(f"{t}: shares must be a whole number, 0 or more")
        elif n > account.shares[t] and n * prices[t] > config.MAX_WEIGHT * value:
            out.append(f"{t}: more than {config.MAX_WEIGHT:.0%} of the account")
    return out


def fill(account, target, day, opens):
    """Sell first, then buy as much as the cash allows."""
    trades = []
    changes = {t: n - account.shares[t] for t, n in target.items()}
    for t, change in sorted(changes.items(), key=lambda x: x[1]):
        price = opens[t]
        if change > 0:
            change = min(change, int(account.cash / (price * (1 + config.COST))))
        if change == 0:
            continue
        account.cash -= change * price + abs(change) * price * config.COST
        account.shares[t] += change
        if change > 0:
            account.buys[t].append((day, price))
        elif account.shares[t] == 0:
            account.buys[t] = []
        trades.append((day, t, change, price))
    return trades


def simulate(bars, first, decide):
    """Run from day `first`. decide(bars, i, account) returns target shares per
    ticker, or None for no trade. Returns (account, daily values, trades, notes)."""
    account, trades, notes = new_account(), [], []
    values = [account.value({t: bars.close[t][first] for t in config.TICKERS})]
    for i in range(first, len(bars.dates) - 1):
        closes = {t: bars.close[t][i] for t in config.TICKERS}
        target = decide(bars, i, account)
        if target:
            bad = problems(target, account, closes)
            if bad:
                notes.append((bars.dates[i], "ignored: " + "; ".join(bad)))
            else:
                account.decisions += 1
                trades += fill(account, target, i + 1, {t: bars.open[t][i + 1] for t in config.TICKERS})
        values.append(account.value({t: bars.close[t][i + 1] for t in config.TICKERS}))
    return account, values, trades, notes


def worst_fall(values):
    top, worst = values[0], 0.0
    for v in values:
        top = max(top, v)
        worst = max(worst, 1 - v / top)
    return worst
