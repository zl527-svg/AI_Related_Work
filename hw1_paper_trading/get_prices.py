"""Download prices.

    pip install yfinance
    python get_prices.py              recent prices for the tickers in config.py

    pip install arch
    python get_prices.py --practice   S&P 500 and Nasdaq index, 1999 to 2018, offline
"""
import datetime
import sys
import zoneinfo

import config
import market


def save(table, folder, ticker):
    path = market.HERE / folder
    path.mkdir(exist_ok=True)
    table = table[["Open", "High", "Low", "Close"]].dropna()
    table.index = [d.strftime("%Y-%m-%d") for d in table.index]
    table.to_csv(path / f"{ticker}.csv", index_label="Date")
    print(f"{ticker}: {len(table)} days, last {table.index[-1]}")


def main():
    if "--practice" in sys.argv:
        from arch.data import nasdaq, sp500
        save(sp500.load(), "prices_practice", "SPY")
        save(nasdaq.load(), "prices_practice", "QQQ")
        return
    import yfinance as yf
    now = datetime.datetime.now(zoneinfo.ZoneInfo("America/New_York"))
    for t in config.TICKERS:
        table = yf.Ticker(t).history(period="2y", auto_adjust=False)
        if table.empty:
            raise SystemExit(f"No prices for {t}. Check your connection.")
        if now.hour < 16 or (now.hour == 16 and now.minute < 15):   # today is not finished
            table = table[[d.date() < now.date() for d in table.index]]
        save(table, "prices", t)


if __name__ == "__main__":
    main()
