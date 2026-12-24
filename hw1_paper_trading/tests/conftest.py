import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import config
import market


# The tests check the code, not your choices, so they always use these settings.
FIXED = dict(TICKERS=["SPY", "QQQ"], STRATEGY="turtle", START_CASH=100_000, COST=0.0,
             ENTRY_DAYS=20, EXIT_DAYS=10, N_DAYS=20, RISK=0.0025, MAX_UNITS=4,
             ADD_STEP=0.5, STOP=2.0, MAX_WEIGHT=0.5, AVERAGE_DAYS=200, CHECK_DAY=0,
             TARGET_VOL=0.15)


@pytest.fixture(autouse=True)
def fixed_settings(monkeypatch):
    for name, value in FIXED.items():
        monkeypatch.setattr(config, name, value)


@pytest.fixture
def make_bars():
    """Bars where SPY follows `closes` with a daily range of 2, and QQQ is flat."""
    def make(closes, opens=None):
        flat = [50.0] * len(closes)
        c = {"SPY": [float(x) for x in closes], "QQQ": flat}
        o = {"SPY": [float(x) for x in (opens or closes)], "QQQ": flat}
        high = {t: [x + 1 for x in v] for t, v in c.items()}
        low = {t: [x - 1 for x in v] for t, v in c.items()}
        return market.Bars([f"d{i:04d}" for i in range(len(closes))], o, high, low, c)
    return make
