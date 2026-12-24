"""Settings. If you change a number here, change it in AGENTS.md too."""

TICKERS = ["SPY", "QQQ"]
START_CASH = 100_000
COST = 0.0             # share of each trade lost to costs (week 3: 0.0005)

ENTRY_DAYS = 20        # buy when the close is above the high of this many days
EXIT_DAYS = 10         # sell when the close is below the low of this many days
N_DAYS = 20            # days used for N, the average daily range
RISK = 0.0025          # one unit moves the account by this much when price moves 1 N
MAX_UNITS = 4
ADD_STEP = 0.5         # add a unit each time price rises this many N
STOP = 2.0             # sell when price falls this many N below the last buy
MAX_WEIGHT = 0.5       # most of the account that may sit in one ticker
