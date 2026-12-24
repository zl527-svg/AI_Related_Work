"""Make today's decision. Run after the close and before the next open.

    python decide.py              write the agent's decision
    python decide.py SPY=30       change it: 30 shares of SPY, the agent for the rest
    python decide.py --look       only show it
"""
import argparse
import datetime
import json
import zoneinfo

import config
import decisions
import market
import strategies


def opened_since(day, now):
    """Has a weekday 9:30 New York open passed since the close of `day`?
    Holidays are not known here, so this only leads to a warning."""
    d = datetime.date.fromisoformat(day) + datetime.timedelta(days=1)
    while d.weekday() >= 5:
        d += datetime.timedelta(days=1)
    return now.replace(tzinfo=None) >= datetime.datetime.combine(d, datetime.time(9, 30))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("change", nargs="*", help="TICKER=SHARES")
    p.add_argument("--look", action="store_true")
    args = p.parse_args()

    bars = market.load()
    today, i = bars.dates[-1], len(bars.dates) - 1
    path = decisions.FOLDER / f"{today}.json"
    if path.exists() and not args.look:
        raise SystemExit(f"{path.name} already exists. Decisions are not changed afterwards.")

    saved = decisions.read_all() if decisions.FOLDER.exists() else {}
    account = market.new_account()
    if saved:
        first = bars.dates.index(min(saved))
        account = market.simulate(bars, first, decisions.follow(saved))[0]

    plan = strategies.explain(bars, i, account)
    target = {t: n for t, (n, _) in plan.items()}
    for change in args.change:
        ticker, _, number = change.partition("=")
        if not number.isdigit():
            raise SystemExit("Write changes like SPY=30")
        target[ticker.upper()] = int(number)

    closes = {t: bars.close[t][i] for t in config.TICKERS}
    now = datetime.datetime.now(zoneinfo.ZoneInfo("America/New_York"))
    if opened_since(today, now):
        print("WARNING: the market has probably opened since these prices. Run\n"
              "get_prices.py first. A decision made after the open does not count.\n")
    print(f"Prices up to {today}. Account: ${account.value(closes):,.0f}, cash ${account.cash:,.0f}\n")
    for t in config.TICKERS:
        n, reason = plan[t]
        print(f"{t}: have {account.shares[t]}, agent says {n}  ({reason})")
        if target[t] != n:
            print(f"     you say {target[t]}")
    bad = market.problems(target, account, closes)
    if bad:
        raise SystemExit("\nNot saved: " + "; ".join(bad))
    if args.look:
        return
    decisions.FOLDER.mkdir(exist_ok=True)
    path.write_text(json.dumps({
        "based_on": today, "made_at": now.isoformat(timespec="seconds"),
        "target_shares": target,
        "agent_said": {t: n for t, (n, _) in plan.items()},
        "reasons": {t: r for t, (_, r) in plan.items()},
        "changed_by_me": target != {t: n for t, (n, _) in plan.items()}}, indent=2) + "\n",
        encoding="utf-8")
    print(f"\nSaved {path.name}. It is filled at the next open.")


if __name__ == "__main__":
    main()
