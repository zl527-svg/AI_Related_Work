"""Compare you, the agent left alone, and simply holding, from your first decision."""
import config
import decisions
import market
import strategies


def hold(bars, i, account):
    """Put half of the account in each ticker once and never touch it."""
    if any(account.shares.values()):
        return None
    share = min(config.MAX_WEIGHT, 1 / len(config.TICKERS))
    return {t: int(share * account.cash / bars.close[t][i]) for t in config.TICKERS}


def table(bars, first, players):
    print(f"{'':22s}{'value':>12s}{'gain':>9s}{'worst fall':>12s}{'trades':>8s}")
    for name, decide in players:
        _, values, trades, notes = market.simulate(bars, first, decide)
        print(f"{name:22s}{values[-1]:12,.0f}{values[-1] / values[0] - 1:9.1%}"
              f"{market.worst_fall(values):12.1%}{len(trades):8d}")
        for date, note in notes:
            print(f"    {date} {note}")


def main():
    bars = market.load()
    saved = decisions.read_all() if decisions.FOLDER.exists() else {}
    if not saved:
        raise SystemExit("No decisions yet. Run decide.py first.")
    unknown = sorted(set(saved) - set(bars.dates))
    if unknown:
        raise SystemExit("No prices for: " + ", ".join(unknown))
    first = bars.dates.index(min(saved))
    days = bars.dates[first:]
    print(f"{days[0]} to {days[-1]}: {len(days)} trading days, "
          f"{sum(d not in saved for d in days)} without a decision (no trade)\n")
    table(bars, first, [("You", decisions.follow(saved)),
                        ("Agent left alone", strategies.agent()), ("Buy and hold", hold)])


if __name__ == "__main__":
    main()
