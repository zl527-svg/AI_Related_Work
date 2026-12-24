import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import config
import market


@pytest.fixture(autouse=True)
def default_costs(monkeypatch):
    monkeypatch.setattr(config, "COST", 0.0)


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
