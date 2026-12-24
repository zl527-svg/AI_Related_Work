"""Orders, missing days, and forbidden decisions."""
import config
import market


def run(bars, decisions):
    return market.simulate(bars, 0, lambda b, i, a: decisions.get(i))


def test_filled_at_the_next_open(make_bars):
    bars = make_bars([100, 110, 120], opens=[100, 105, 120])
    account, values, trades, _ = run(bars, {0: {"SPY": 100}})
    assert trades == [(1, "SPY", 100, 105.0)]
    assert account.cash == 100_000 - 100 * 105
    assert values == [100_000, 100_000 + 100 * 5, 100_000 + 100 * 15]


def test_no_decision_means_no_trade(make_bars):
    bars = make_bars([100] * 6)
    account, _, trades, _ = run(bars, {0: {"SPY": 100}})
    assert len(trades) == 1 and account.shares["SPY"] == 100


def test_never_borrows(make_bars):
    bars = make_bars([100, 300], opens=[100, 300])              # opens three times higher
    account, *_ = run(bars, {0: {"SPY": 500, "QQQ": 1000}})
    assert account.cash >= 0


def test_sells_before_buying(make_bars):
    bars = make_bars([100] * 3)
    bars.open["QQQ"][2] = 80.0                                  # needs the cash from SPY
    account, *_ = run(bars, {0: {"SPY": 500, "QQQ": 100}, 1: {"QQQ": 1000, "SPY": 0}})
    assert account.shares == {"SPY": 0, "QQQ": 1000}


def test_costs(make_bars, monkeypatch):
    monkeypatch.setattr(config, "COST", 0.001)
    bars = make_bars([100] * 3)
    account, *_ = run(bars, {0: {"SPY": 100}, 1: {"SPY": 0}})
    assert abs(account.cash - (100_000 - 20)) < 1e-6


def test_bad_decisions_are_ignored(make_bars):
    bars = make_bars([100] * 3)
    for bad in ({"TSLA": 1}, {"SPY": -5}, {"SPY": 1.5}, {"SPY": 501}, {"SPY": True}):
        account, _, trades, notes = run(bars, {0: bad})
        assert not trades and len(notes) == 1, bad


def test_worst_fall():
    assert abs(market.worst_fall([100, 120, 90, 130, 117]) - 0.25) < 1e-9
