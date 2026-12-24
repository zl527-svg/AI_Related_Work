"""Run the agent on old prices.

    python get_prices.py --practice
    python practice.py                     1999 to 2018
    python practice.py 2008-01-01 2009-12-31
"""
import sys

import market
import strategies
from settle import hold, table


def main():
    bars = market.load("prices_practice")
    start, end = (sys.argv[1:] + ["", "9999"][len(sys.argv) - 1:])[:2]
    keep = [i for i, d in enumerate(bars.dates) if d <= end]
    first = next((i for i in keep if bars.dates[i] >= start and i >= 60), None)
    if first is None:
        raise SystemExit("No prices in that period.")
    cut = lambda x: {t: v[:len(keep)] for t, v in x.items()}
    bars = market.Bars(bars.dates[:len(keep)], cut(bars.open), cut(bars.high),
                       cut(bars.low), cut(bars.close))
    print(f"{bars.dates[first]} to {bars.dates[-1]}\n")
    table(bars, first, [("Agent left alone", strategies.agent()), ("Buy and hold", hold)])


if __name__ == "__main__":
    main()
